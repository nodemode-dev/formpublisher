# Getting Started

## Requirements

Node 22.12 or newer and Python 3.12. The desktop app also needs Rust 1.97.0 (pinned in `src-tauri/rust-toolchain.toml`) and the Tauri 2 toolchain, and runs on macOS 13 or newer on Apple silicon and macOS 14 or newer on Intel. `./formpublisher doctor` checks the toolchain, the installs and the ports, and prints a vendor row (in step at a version, or the first problem). `formpublisher.bat doctor` on Windows prints the same row; it has been run under Wine, not on real Windows.

## Install and run

```bash
./formpublisher_oc_install        # the engine venv (backend/venv) and the interface packages
./formpublisher                   # the engine on 127.0.0.1:8280 and the interface on http://localhost:5280
```

The install uses the hashed lock (`pip install --require-hashes -r backend/requirements.lock`); after you change a requirements file, run `python setup/lock_requirements.py` and commit the locks. `./build_app` makes the desktop app start to finish (log in `build_app.log`). Windows: `formpublisher_oc_install.bat`, `formpublisher.bat`, `build_app.bat`. `./formpublisher agents install` connects Claude Code, Codex, Cursor, Antigravity and OpenCode; an installed app does the same with its own engine program (see [[Agents-and-MCP]]).

`./formpublisher backend` and `./formpublisher frontend` start one half each. One process serving the built interface: `./formpublisher build`, then `./formpublisher serve` (http://127.0.0.1:8280).

## The desktop app

`./build_app` freezes the engine with PyInstaller into the folder `src-tauri/engine/` (its `formpublisher-engine` program, with the built interface, the four demo sites, the manual, the `formweb-core` compiler and Playwright with its Node.js driver inside; `formpublisher-engine --selfcheck` proves it starts) and builds the Tauri 2 shell around it, which ships that folder as the resource folder `engine`. The app shows a small splash, starts the engine, and reveals the window when the interface has drawn, with no white flash. A second launch focuses the running window. Closing the last window, or a terminate or interrupt signal, stops the engine and anything it started, and an engine whose app has disappeared leaves within about 2 seconds. When the engine does not start, a dialog says why, with the engine's last 12 lines and the path of its log, engine.log in the logs folder of the data folder. Help > Documentation opens the manual in a sheet in the window, with the network off too.

The port rule: `FORMPUBLISHER_PORT` when set, else 8280 when free, else any free port. An engine that engine.json names and that still answers is ended and replaced, never reused. The engine writes engine.json (`app`, `port`, `pid`, `version`, `started`) in the data folder once it is up, so FormWeb's Send to FormPublisher finds the app on any port; when the app is closed FormWeb leaves the site in the inbox and the engine imports it from there. In the desktop app, Open Folder uses the system folder panel and Reveal Site Folder opens only paths inside the data folder. See the manual's "The desktop app".

## Download the app

Released builds come from FormCompiler: each release is a draft `vX.Y.Z` on this repository's releases page (https://github.com/nodemode-dev/formpublisher/releases), published by the maintainer, with installers for macOS (Apple silicon and Intel), Windows x64 and Linux x64 (deb, AppImage and rpm). See [[Releasing]].

## The Android APK

FormCompiler's experimental Android job builds `formpublisher-<version>-android-arm64.apk` and attaches it to the release when the job succeeds. It needs Android 14 (API 34) or later on 64-bit Arm. Download it on the device, allow installs from that source when Android asks, and open it. It is in testing and has not been run on a physical device by the maintainers; [[Android]] has what works there. To build it yourself: `setup/build_android` (Java 17, the Android SDK, Node 22, `python3.13`, and Rust with the `aarch64-linux-android` target), which writes `release-dist/formpublisher-<version>-android-arm64.apk`.

## The first import

1. In FormWeb, export the site to get a `site-export.zip`.
2. In FormPublisher, drop the zip on Home, or run `./formpublisher run import site-export.zip`.
3. The site opens in a tab. Its routes are listed in the routes strip, with the count in the status bar.
4. `./formpublisher run routes SITE-ID` prints the same list; `./formpublisher run sites` shows each site's id.

## Where things are kept

Imported sites and settings live in FormPublisher's data folder: `~/FormPublisher`, or the folder named by `FORMPUBLISHER_HOME`; the engine's log is engine.log in its logs folder (1 MB, 3 older files kept), and `engine.key` there is the key the command line and the MCP server send with a change (readable only by you, new at every engine start). Signing keys are listed in index.json in its keys folder; their private halves are in the system password store, or in an encrypted file where there is none, and they are made, imported, exported and removed in Preferences, under Signing keys (the browser the deep check drives is under Checks). Its agent-tabs folder holds a folder for each open tab of the agent dock (View, Agent Dock, `Mod+J`), which runs a shell or Claude Code, Codex, OpenCode, Grok Build, Cursor, Antigravity or Ollama with FormPublisher's tools connected. Removed sites, builds, keys and prepared folders go to its trash folder; Home's Trash page restores them (entries from before 0.1.4 too, and one whose place is unknown asks where it goes) or deletes them for good. Home sits under the title bar, so the menubar and Preferences work over it, and Recent sites stay still when a site arrives: a row says how many arrived and Show re-sorts. Keyboard Shortcuts (Mod and the slash key) lets you rebind any command with Change and Reset.

## Ports

| Port | What |
| --- | --- |
| 8280 | the engine, on 127.0.0.1 (`FORMPUBLISHER_PORT`) |
| 8281 | the site host for the preview, on 127.0.0.1 (`FORMPUBLISHER_HOST_PORT`) |
| 5280 | the Vite interface, localhost only |
| 5281 | the Vite preview of a production build |
