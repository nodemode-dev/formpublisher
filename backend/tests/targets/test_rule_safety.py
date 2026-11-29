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
