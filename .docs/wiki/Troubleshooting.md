# Troubleshooting

Known failure modes, from the manual's "When something goes wrong", the CHANGELOG and the HASHOUT logs, each with its fix. The engine's log is engine.log in the logs folder of the data folder (`~/FormPublisher` unless `FORMPUBLISHER_HOME` moves it); it rotates at 1 MB and keeps 3 older files.

## Starting

| Symptom | Cause and fix |
| --- | --- |
| The window cannot reach the engine | Run `./formpublisher doctor` and check that 8280 is listening |
| The desktop app shows a dialog that it could not start | The dialog says why (engine missing, not started, stopped, no answer within 90 seconds, or another version answered) with the last 12 log lines. A missing engine program means the install is damaged: install again |
| A port is taken | Stop what uses 8280, 8281, 5280 or 5281, or set `FORMPUBLISHER_PORT` or `FORMPUBLISHER_HOST_PORT`. The desktop app and the site host pick a free port by themselves |
| Linux AppImage crashed at start on Wayland | Fixed in v0.13.0: it uses the system's Wayland libraries; `FORMPUBLISHER_BUNDLED_WAYLAND=1` keeps the AppImage's own |
| Windows: installing over an open copy stopped with an error | Fixed in v0.13.0: the installer ends a running `formpublisher-engine.exe` first |
| macOS says FormPublisher cannot be opened, or that Apple cannot check it | A build signed but not notarized: open it once, then System Settings, Privacy and Security, Open Anyway |

## Keys and permissions

| Symptom | Cause and fix |
| --- | --- |
| The command line or MCP server answers 403 `forbidden` | It could not read engine.key in the data folder. Use the same `FORMPUBLISHER_HOME` as the engine, check the engine is running, and run as the user who started it |
| A browser tab on the desktop app's engine cannot change anything | Only the app's window has its key; use the app or the command line |
| "The system password store did not answer; unlock it and try again." | Unlock the Keychain, Credential Manager or Secret Service (on Linux start GNOME Keyring or KWallet) and run the action again |
| A key store that cannot be opened | Since v0.14.0 it is reported with its reason and never read as empty or overwritten |
| Verify says "Signed by a key you do not have." | The package is intact but not signed by one of your keys; import the signer's key if it should be yours |

## Sites and checks

| Symptom | Cause and fix |
| --- | --- |
| An import is refused | The message names the reason: not a zip, no `routes.json`, or no FormWeb on loopback |
| A `.fweb` import answers 422 | Build the compiler: `./setup/install_compiler` (`setup/install_compiler.bat` on Windows) |
| A `.fpub` is refused | The message names the failed check; save it again from the source build |
| `deep.unavailable` | Install Chrome or Edge, or set the browser in Preferences, Checks. From source also run `./formpublisher_oc_install` |
| A form posts to `http://127.0.0.1:8240` | FormWeb's own address, written by its plain export; the check `forms.local-address` names the page. Follow Forms in the hosting guide |
| The preview shows a short text page | Nothing is mounted (503); open the site again |

## Agents

| Symptom | Cause and fix |
| --- | --- |
| The dock does not offer a program | Install it with the line the dock shows, or set its `FORMPUBLISHER_*_BIN` variable before starting; the engine remembers what it found for 30 seconds |
| "This computer gives the engine no terminal" | No pseudo-terminal (`no-pty`); terminal tabs cannot open, the rest works. On Android terminal tabs are never offered |
| Windows: an agent tab failed on a space in the user folder | Fixed in v0.13.0: short path names and pasted first requests |

## Building

| Symptom | Cause and fix |
| --- | --- |
| Android build: the Chaquopy runtime download is turned away | Fixed in v0.14.1: Google's mirror as a second source, with a pinned fingerprint |
| Android build: "No module named 'packaging'" in the notices step | Fixed in v0.14.1: the build venv installs packaging |
| `python setup/lock_requirements.py --check` fails | A requirements file changed without its lock; run `python setup/lock_requirements.py` and commit the locks |
| `./formpublisher vendor --check` fails | The vendored FormWeb crates are out of step with `vendor/formweb-native/VENDOR.md`; bring them back in step before building `formweb-core` |
| `./formpublisher agents sync --check` fails | Run `./formpublisher agents sync` and commit `docs/mcp-tools.json` and `.agents/skills` |

## Related

[[Getting-Started]] · [[Development-Workflow]] · [[Android]]
