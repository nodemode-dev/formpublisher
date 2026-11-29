import asyncio
import json
import re

import pytest
from conftest import asgi_call

from .support import REPO, run_tool, setup_tool_copy

NOTICES = "THIRD-PARTY-NOTICES.txt"
PARTS = ["setup/notices_crates.py", "setup/notices_python.py", "backend/requirements.lock", "frontend/package-lock.json",
         "src-tauri/Cargo.lock", "vendor/formweb-native/Cargo.lock", "vendor/formweb-native/LICENSE", NOTICES]
RULE = "=" * 78


@pytest.fixture
def notices(tmp_path):
    script = setup_tool_copy(tmp_path, "notices.py", PARTS)
    return script, tmp_path / NOTICES


def sections(text: str) -> list[str]:
    return text.split(RULE + "\n")


def without(text: str, header: str) -> str:
    return (RULE + "\n").join(part for part in sections(text) if not part.startswith(header + "\n"))


def lock_pin(name: str) -> str:
    found = re.search(rf"^{re.escape(name)}==([^\s;\\]+)", (REPO / "backend" / "requirements.lock").read_text(encoding="utf-8"), re.M)
    assert found
    return found.group(1)


def test_the_shipped_notices_cover_everything_that_ships(notices):
    script, _file = notices
    done = run_tool(script, "--check")
    assert done.returncode == 0, done.stdout + done.stderr
    assert done.stdout.strip() == "third-party notices cover everything that ships"


def test_a_missing_python_package_is_named(notices):
    script, file = notices
    header = f"python: fastapi {lock_pin('fastapi')}"
    file.write_text(without(file.read_text(encoding="utf-8"), header), encoding="utf-8")
    done = run_tool(script, "--check")
    assert done.returncode == 1
    assert f"python fastapi {lock_pin('fastapi')} ships but has no notice" in done.stdout


def test_a_package_pinned_at_a_new_version_is_reported_both_ways(notices, tmp_path):
    script, _file = notices
    lock = tmp_path / "backend" / "requirements.lock"
    old = lock_pin("keyring")
    lock.write_text(lock.read_text(encoding="utf-8").replace(f"keyring=={old}", "keyring==99.0.0"), encoding="utf-8")
    done = run_tool(script, "--check")
    assert done.returncode == 1
    assert "python keyring 99.0.0 ships but has no notice" in done.stdout
    assert f"python keyring {old} has a notice but no longer ships" in done.stdout


def test_a_build_tool_is_not_required_to_have_a_notice(notices):
    script, file = notices
    text = file.read_text(encoding="utf-8")
    assert "\npython: pyinstaller " not in text
    assert run_tool(script, "--check").returncode == 0


def test_a_missing_window_package_and_shell_crate_are_named(notices, tmp_path):
    script, file = notices
    lock = json.loads((tmp_path / "frontend" / "package-lock.json").read_text(encoding="utf-8"))
    xterm = lock["packages"]["node_modules/@xterm/xterm"]["version"]
    text = without(file.read_text(encoding="utf-8"), f"npm: @xterm/xterm {xterm}")
    crate = re.search(r"^crate: (tauri) (\S+)$", text, re.M)
    assert crate
    file.write_text(without(text, crate.group(0)), encoding="utf-8")
    done = run_tool(script, "--check")
    assert done.returncode == 1
    assert f"npm @xterm/xterm {xterm} ships but has no notice" in done.stdout
    assert f"crate tauri {crate.group(2)} ships but has no notice" in done.stdout


def test_a_section_without_licence_text_fails_unless_the_crate_ships_none(notices):
    script, file = notices
    text = file.read_text(encoding="utf-8")
    header = f"python: keyring {lock_pin('keyring')}"
    parts = sections(text)
    at = next(i for i, part in enumerate(parts) if part.startswith(header + "\n"))
    parts[at] = "\n".join(line for line in parts[at].split("\n") if not line.startswith("[[ ")) + "\n"
    file.write_text((RULE + "\n").join(parts), encoding="utf-8")
    done = run_tool(script, "--check")
    assert done.returncode == 1
    assert f"python keyring {lock_pin('keyring')} has no licence text" in done.stdout
    assert "crate objc2 " not in done.stdout


def test_a_missing_notices_file_fails(notices):
    script, file = notices
    file.unlink()
    done = run_tool(script, "--check")
    assert done.returncode == 1
    assert f"{NOTICES} is missing" in done.stdout


def test_the_engine_serves_the_notices_the_app_ships():
    from app.main import app

    status, headers, raw = asyncio.run(asgi_call(app, "GET", "/api/notices"))
    assert status == 200
    assert headers["content-type"].startswith("text/plain")
    assert raw == (REPO / NOTICES).read_bytes()
    assert f"\npython: cryptography {lock_pin('cryptography')}\n".encode() in raw
