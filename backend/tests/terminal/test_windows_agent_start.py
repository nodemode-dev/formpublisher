import pytest

from app.services import windows_start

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

PROMPT = 'fix "this" & that, 100% (now)\nthen stop'


def shim(folder, text, target):
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "claude.cmd"
    path.write_text(text.replace("{target}", target), encoding="utf-8")
    return path


def test_npm_script_shim_runs_its_script_with_node_and_no_command_interpreter(tmp_path):
    npm = tmp_path / "npm"
    script = npm / "node_modules" / "@anthropic-ai" / "claude-code" / "cli.js"
    script.parent.mkdir(parents=True)
    script.write_text("", encoding="utf-8")
    node = tmp_path / "nodejs" / "node.exe"
    node.parent.mkdir()
    node.write_bytes(b"")
    path = shim(npm, NPM_SHIM, "node_modules\\@anthropic-ai\\claude-code\\cli.js")
    argv = windows_start.start_argv([str(path), "--", PROMPT], {"PATH": str(node.parent), "COMSPEC": "cmd.exe"}, "win32")
    assert argv == [str(node), str(script), "--", PROMPT]


def test_npm_exe_shim_runs_its_program_directly(tmp_path):
    npm = tmp_path / "npm"
    program = npm / "node_modules" / "tool" / "bin" / "claude.exe"
    program.parent.mkdir(parents=True)
    program.write_bytes(b"")
    path = shim(npm, EXE_SHIM, "node_modules\\tool\\bin\\claude.exe")
    assert windows_start.start_argv([str(path), "--", PROMPT], {"PATH": ""}, "win32") == [str(program), "--", PROMPT]


def test_shim_whose_target_climbs_out_of_its_folder_is_not_followed(tmp_path):
    npm = tmp_path / "npm"
    outside = tmp_path / "claude.exe"
    outside.write_bytes(b"")
    path = shim(npm, EXE_SHIM, "..\\claude.exe")
    argv = windows_start.start_argv([str(path), "--version"], {"PATH": "", "COMSPEC": "cmd.exe"}, "win32")
    assert argv == ["cmd.exe", "/c", str(path), "--version"]


UNSAFE_WORDS = ["a&b", "a|b", "a<b", "a>b", "a^b", "(x)", "x)", "hi!", "100%", "%PATH%", 'say "hi"', "one\ntwo", "tab\there",
                "bell\x07", "nul\x00", "del\x7f", "fix this & that", "with space (and parens)", "spaced 50% off"]


@pytest.mark.parametrize("word", UNSAFE_WORDS)
def test_word_the_command_interpreter_would_change_is_refused_for_an_unreadable_shim(tmp_path, word):
    path = tmp_path / "claude.bat"
    path.write_text("@echo off\r\n", encoding="utf-8")
    with pytest.raises(ValueError, match="standard input or a file"):
        windows_start.start_argv([str(path), "--", word], {"PATH": ""}, "win32")


@pytest.mark.parametrize("word", UNSAFE_WORDS)
def test_word_the_command_interpreter_would_change_is_refused_for_a_cmd_file_that_is_not_an_npm_shim(tmp_path, word):
    path = tmp_path / "claude.cmd"
    path.write_text("@echo off\r\nrun.exe %*\r\n", encoding="utf-8")
    with pytest.raises(ValueError):
        windows_start.start_argv([str(path), "--", word], {"PATH": ""}, "win32")


def test_plain_words_still_go_through_the_command_interpreter_for_an_unreadable_shim(tmp_path):
    path = tmp_path / "Program Files" / "claude.bat"
    path.parent.mkdir()
    path.write_text("@echo off\r\n", encoding="utf-8")
    argv = windows_start.start_argv([str(path), "--", "fix this, then stop"], {"PATH": "", "COMSPEC": "cmd.exe"}, "win32")
    assert argv == ["cmd.exe", "/c", str(path), "--", "fix this, then stop"]


@pytest.mark.parametrize("word", UNSAFE_WORDS)
def test_readable_npm_shim_passes_every_word_unchanged(tmp_path, word):
    npm = tmp_path / "npm"
    program = npm / "node_modules" / "tool" / "bin" / "claude.exe"
    program.parent.mkdir(parents=True)
    program.write_bytes(b"")
    path = shim(npm, EXE_SHIM, "node_modules\\tool\\bin\\claude.exe")
    assert windows_start.start_argv([str(path), "--", word], {"PATH": ""}, "win32") == [str(program), "--", word]


def test_words_are_not_checked_off_windows(tmp_path):
    argv = windows_start.start_argv(["/usr/bin/claude", "--", PROMPT], {"SHELL": "/bin/sh"}, "linux")
    assert argv[:3] == ["/bin/sh", "-l", "-c"]


def test_program_path_holding_an_ampersand_is_refused(tmp_path):
    path = tmp_path / "a&b" / "claude.bat"
    path.parent.mkdir()
    path.write_text("@echo off\r\n", encoding="utf-8")
    with pytest.raises(ValueError):
        windows_start.start_argv([str(path), "--version"], {"PATH": ""}, "win32")
