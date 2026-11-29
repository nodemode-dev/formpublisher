import io
import json
import zipfile

import pytest

from .support import ALL, PAGES, api, made, other_site, out, server_block, directives  # noqa: F401

UP = "/".join([".."] * 6)


def stray_pages(folder, site=None):
    return [p for p in folder.rglob("*") if p.is_file() and "outside-page" in p.as_posix() and (site is None or site not in p.parents)]


@pytest.mark.parametrize("source", [f"/{UP}/outside-page.html", f"/{UP}/outside-page/", "/a/./b/../../outside-page.html"])
def test_github_pages_redirect_with_dot_segments_writes_no_page_outside_the_site_folder(tmp_path, client, api, source):
    run = other_site(tmp_path, client, api, PAGES, [{"from": source, "to": "/about/", "status": 301}], ["github-pages"])
    site = out(run, "github-pages") / "site"
    assert stray_pages(tmp_path, site) == []
    assert any(source in w and "skipped" in w for w in run["results"]["github-pages"]["warnings"])


def test_github_pages_redirect_whose_target_holds_a_line_break_is_skipped(tmp_path, client, api):
    run = other_site(tmp_path, client, api, PAGES, [{"from": "/moved", "to": "/about/\nnext line", "status": 301}], ["github-pages"])
    site = out(run, "github-pages") / "site"
    assert not (site / "moved/index.html").exists()
    assert any("/moved" in w and "skipped" in w for w in run["results"]["github-pages"]["warnings"])


def test_github_pages_redirect_with_dot_segments_is_skipped_by_verify_too(tmp_path, client, api):
    run = other_site(tmp_path, client, api, PAGES, [{"from": f"/{UP}/outside-page.html", "to": "/about/", "status": 301}], ["github-pages"])
    answer = api.post(f"/api/publish/{run['build']}/github-pages/verify")
    assert answer.status_code == 200, answer.text
    assert answer.json()["ok"] is True
    assert stray_pages(tmp_path) == []


def entries(data):
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        return [(info.filename, archive.read(info)) for info in archive.infolist()]


def pack(rows):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, payload in rows:
            archive.writestr(name, payload)
    return buffer.getvalue()


def imported_with_headers(tmp_path, client, api, made, headers):
    answer = api.get(f"/api/builds/{made['build']}/fpub")
    assert answer.status_code == 200
    rows = []
    for name, payload in entries(answer.content):
        if name == "publish.json":
            manifest = json.loads(payload)
            manifest["headers"] = headers
            payload = json.dumps(manifest).encode("utf-8")
        rows.append((name, payload))
    target = tmp_path / "edited.fpub"
    target.write_bytes(pack(rows))
    back = client.import_path(str(target))
    prepared = api.post("/api/publish/prepare", {"build": back["build"]["id"], "targets": ALL})
    assert prepared.status_code == 200, prepared.text
    return prepared.json()["results"]


BAD_NAME = 'X-A "1" always; location /extra { return 204; } add_header X-B'


def test_header_name_that_is_not_an_http_token_adds_no_nginx_directive(tmp_path, client, api, made):
    results = imported_with_headers(tmp_path, client, api, made, [{"for": "/*", "values": {BAD_NAME: "1", "X-Good": "yes"}}])
    server = server_block((out({"results": results}, "nginx") / "formpublisher.conf").read_text(encoding="utf-8"))
    assert [args for args, _ in directives(server, "location") if args and args[0] == "/extra"] == []
    assert {args[0]: args[1] for args, _ in directives(server, "add_header")} == {"X-Good": "yes"}
    assert any("not a valid header" in w for w in results["nginx"]["warnings"])


def test_header_value_ending_in_a_backslash_stays_one_nginx_string(tmp_path, client, api, made):
    results = imported_with_headers(tmp_path, client, api, made, [{"for": "/*", "values": {"X-Path": "C:\\dir\\", "X-Next": "after"}}])
    server = server_block((out({"results": results}, "nginx") / "formpublisher.conf").read_text(encoding="utf-8"))
    assert {args[0]: args[1] for args, _ in directives(server, "add_header")} == {"X-Path": "C:\\dir\\", "X-Next": "after"}


@pytest.mark.parametrize("target", ["netlify", "cloudflare-pages"])
def test_header_value_with_a_line_break_adds_no_rule_to_the_headers_file(tmp_path, client, api, made, target):
    results = imported_with_headers(tmp_path, client, api, made, [{"for": "/*", "values": {"X-Note": "one\n/other/*\n  X-Other: two", "X-Good": "yes"}}])
    text = (out({"results": results}, target) / "site/_headers").read_text(encoding="utf-8")
    assert "/other/*" not in text
    assert text == "/*\n  X-Good: yes\n"


def test_header_rule_whose_path_holds_a_line_break_is_left_out_of_every_host(tmp_path, client, api, made):
    results = imported_with_headers(tmp_path, client, api, made, [{"for": "/*\n/other/*", "values": {"X-Good": "yes"}}])
    for target in ("netlify", "cloudflare-pages"):
        assert (out({"results": results}, target) / "site/_headers").read_text(encoding="utf-8") == "# No custom headers.\n"
    vercel = json.loads((out({"results": results}, "vercel") / "site/vercel.json").read_text(encoding="utf-8"))
    assert "headers" not in vercel


def test_header_name_starting_with_a_hash_stays_one_nginx_directive(tmp_path, client, api, made):
    results = imported_with_headers(tmp_path, client, api, made, [{"for": "/*", "values": {"#X-A": "1", "X-Good": "yes"}}])
    server = server_block((out({"results": results}, "nginx") / "formpublisher.conf").read_text(encoding="utf-8"))
    assert {args[0]: args[1] for args, _ in directives(server, "add_header")} == {"#X-A": "1", "X-Good": "yes"}


@pytest.mark.parametrize("value", ["one\x85two", "one\u2028two"])
def test_header_value_with_a_unicode_line_break_adds_no_rule_to_the_headers_file(tmp_path, client, api, made, value):
    results = imported_with_headers(tmp_path, client, api, made, [{"for": "/*", "values": {"X-Note": value, "X-Good": "yes"}}])
    assert (out({"results": results}, "netlify") / "site/_headers").read_text(encoding="utf-8") == "/*\n  X-Good: yes\n"


def test_github_pages_redirect_whose_address_holds_a_colon_is_skipped(tmp_path, client, api):
    run = other_site(tmp_path, client, api, PAGES, [{"from": "/about/index.html:extra", "to": "/", "status": 301}], ["github-pages"])
    site = out(run, "github-pages") / "site"
    assert not (site / "about/index.html:extra").exists()
    assert any("/about/index.html:extra" in w and "skipped" in w for w in run["results"]["github-pages"]["warnings"])
