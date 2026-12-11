import asyncio
import json

import pytest
from conftest import asgi_call

from app.services import agent_lookup

CMD = {"PATH": "", "COMSPEC": "cmd.exe"}

NPM_SHIM = """@ECHO off
GOTO start
:find_dp0
SET dp0=%~dp0
EXIT /b
:start
SETLOCAL
CALL :find_dp0

IF EXIST "%dp0%\\node.exe" (
  SET "_prog=%dp0%\\node.exe"
) ELSE (
  SET "_prog=node"
  SET PATHEXT=%PATHEXT:;.JS;=;%
)

endLocal & goto #_undefined_# 2>NUL || title %COMSPEC% & "%_prog%"  "%dp0%\\{target}" %*
"""

EXE_SHIM = """@ECHO off
GOTO start
:find_dp0
SET dp0=%~dp0
EXIT /b
:start
SETLOCAL
CALL :find_dp0
"%dp0%\\{target}"   %*
"""

PNPM_SHIM = ('@SETLOCAL\r\n@IF NOT DEFINED NODE_PATH (\r\n  @SET "NODE_PATH=C:\\pnpm\\global\\5\\node_modules"\r\n) ELSE (\r\n'
             '  @SET "NODE_PATH=%NODE_PATH%;C:\\pnpm\\global\\5\\node_modules"\r\n)\r\n@IF EXIST "%~dp0\\node.exe" (\r\n'
             '  "%~dp0\\node.exe"  "%~dp0\\{target}" %*\r\n) ELSE (\r\n'
             '  @SET PATHEXT=%PATHEXT:;.JS;=;%\r\n  node  "%~dp0\\{target}" %*\r\n)\r\n')

PROMPT = 'fix "this" & that, 100% (now)\nthen stop'


def shim(folder, text, target, name="claude.cmd"):
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_text(text.replace("{target}", target), encoding="utf-8")
    return path


def made(path, data=b""):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


def test_npm_script_shim_runs_its_script_with_node_and_no_command_interpreter(tmp_path):
    npm = tmp_path / "npm"
    script = made(npm / "node_modules" / "@anthropic-ai" / "claude-code" / "cli.js")
    node = made(npm / "node.exe")
    path = shim(npm, NPM_SHIM, "node_modules\\@anthropic-ai\\claude-code\\cli.js")
    assert agent_lookup.start_argv([str(path), "--", PROMPT], CMD, "win32") == [str(node), str(script), "--", PROMPT]


def test_pnpm_shim_that_sets_node_path_runs_its_script_with_node(tmp_path):
    pnpm = tmp_path / "pnpm"
    script = made(pnpm / "global" / "5" / "node_modules" / "@anthropic-ai" / "claude-code" / "cli.js")
    node = made(pnpm / "node.exe")
    path = shim(pnpm, PNPM_SHIM, "global\\5\\node_modules\\@anthropic-ai\\claude-code\\cli.js", "claude.CMD")
    assert agent_lookup.start_argv([str(path), PROMPT], CMD, "win32") == [str(node), str(script), PROMPT]


def test_npm_exe_shim_runs_its_program_directly(tmp_path):
    npm = tmp_path / "npm"
    program = made(npm / "node_modules" / "tool" / "bin" / "claude.exe")
    path = shim(npm, EXE_SHIM, "node_modules\\tool\\bin\\claude.exe")
    assert agent_lookup.start_argv([str(path), "--", PROMPT], CMD, "win32") == [str(program), "--", PROMPT]


@pytest.mark.parametrize("name", ["claude.CMD", "claude.cmd.", "claude.cmd ", "claude.Cmd::$DATA", "claude.BAT. ."])
def test_shim_named_in_any_letter_case_or_with_trailing_dots_is_still_followed(tmp_path, name):
    npm = tmp_path / "npm"
    program = made(npm / "node_modules" / "tool" / "bin" / "claude.exe")
    path = shim(npm, EXE_SHIM, "node_modules\\tool\\bin\\claude.exe", name)
    assert agent_lookup.start_argv([str(path), "--", PROMPT], CMD, "win32") == [str(program), "--", PROMPT]


@pytest.mark.parametrize("name", ["claude.CMD", "claude.cmd.", "claude.bat ", "claude.Bat::$DATA"])
def test_batch_file_named_in_any_letter_case_or_with_trailing_dots_is_still_checked(tmp_path, name):
    path = made(tmp_path / name, b"@echo off\r\n")
    with pytest.raises(agent_lookup.CommandLineRefused):
        agent_lookup.start_argv([str(path), "--", "a&b"], CMD, "win32")


UNSAFE_WORDS = ["a&b", "a|b", "a<b", "a>b", "a^b", "(x)", "x)", "hi!", "100%", "%PATH%", 'say "hi"', "one\ntwo", "tab\there",
                "bell\x07", "nul\x00", "del\x7f", "fix this & that", "with space (and parens)", "spaced 50% off"]


@pytest.mark.parametrize("word", UNSAFE_WORDS)
def test_word_the_command_interpreter_would_change_is_refused_for_a_batch_file(tmp_path, word):
    path = made(tmp_path / "claude.bat", b"@echo off\r\n")
    with pytest.raises(agent_lookup.CommandLineRefused, match="standard input or a file"):
        agent_lookup.start_argv([str(path), "--", word], CMD, "win32")


@pytest.mark.parametrize("word", UNSAFE_WORDS)
def test_word_the_command_interpreter_would_change_is_refused_for_a_cmd_file_that_is_not_an_npm_shim(tmp_path, word):
    path = made(tmp_path / "claude.cmd", b"@echo off\r\nrun.exe %*\r\n")
    with pytest.raises(OSError):
        agent_lookup.start_argv([str(path), "--", word], CMD, "win32")


def test_plain_words_still_go_through_the_command_interpreter_for_a_batch_file(tmp_path):
    path = made(tmp_path / "Programs" / "claude.bat", b"@echo off\r\n")
    argv = agent_lookup.start_argv([str(path), "--", "fix", "then-stop"], CMD, "win32")
    assert argv == ["cmd.exe", "/c", str(path), "--", "fix", "then-stop"]


def test_program_path_with_a_space_followed_by_a_word_with_a_space_is_refused(tmp_path):
    path = made(tmp_path / "Program Files" / "claude.bat", b"@echo off\r\n")
    short = agent_lookup.short_name(str(path))
    if short == str(path):
        with pytest.raises(agent_lookup.CommandLineRefused, match="drop its quotes"):
            agent_lookup.start_argv([str(path), "--", "fix this, then stop"], CMD, "win32")
    else:
        assert agent_lookup.start_argv([str(path), "--", "fix this, then stop"], CMD, "win32") == ["cmd.exe", "/c", short, "--", "fix this, then stop"]
    assert agent_lookup.start_argv([str(path), "--version"], CMD, "win32") == ["cmd.exe", "/c", str(path), "--version"]


@pytest.mark.parametrize("word", UNSAFE_WORDS)
def test_readable_npm_shim_passes_every_word_unchanged(tmp_path, word):
    npm = tmp_path / "npm"
    program = made(npm / "node_modules" / "tool" / "bin" / "claude.exe")
    path = shim(npm, EXE_SHIM, "node_modules\\tool\\bin\\claude.exe")
    assert agent_lookup.start_argv([str(path), "--", word], CMD, "win32") == [str(program), "--", word]


def test_words_are_not_checked_off_windows():
    argv = agent_lookup.start_argv(["/usr/bin/claude", "--", PROMPT], {"SHELL": "/bin/sh"}, "linux")
    assert argv[:3] == ["/bin/sh", "-l", "-c"]


def test_program_path_holding_an_ampersand_is_refused(tmp_path):
    path = made(tmp_path / "a&b" / "claude.bat", b"@echo off\r\n")
    with pytest.raises(agent_lookup.CommandLineRefused, match="The path of this program"):
        agent_lookup.start_argv([str(path), "--version"], CMD, "win32")


def test_an_agent_tab_refused_by_the_command_interpreter_is_answered_as_a_bad_request(tmp_path, monkeypatch):
    from app.main import app
    from app.services import agent_programs, terminal, window_key

    path = made(tmp_path / "a&b" / "claude.bat", b"@echo off\r\n")
    found = agent_lookup.Found(program="claude", title="Claude Code", path=str(path), state="runs")
    monkeypatch.setattr(terminal, "available", lambda: True)
    monkeypatch.setattr(agent_programs, "_usable", lambda kind: found)
    monkeypatch.setattr(agent_lookup, "windows", lambda platform=None: True)
    body = json.dumps({"kind": "claude", "prompt": PROMPT}).encode()
    headers = {"content-type": "application/json", window_key.HEADER: window_key.LOCAL_KEY}
    status, _, raw = asyncio.run(asgi_call(app, "POST", "/api/terminal", body, headers))
    assert status == 400
    assert "The path of this program" in json.loads(raw)["detail"]
    assert list(agent_programs.tabs_root().iterdir()) == []
