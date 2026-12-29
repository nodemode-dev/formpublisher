# Changelog

## 0.15.3 · 2026-12-29

A small release for Android. On macOS, Windows and Linux nothing changes.

### Changed

- On Android the engine answers only FormPublisher's own window, and FormWeb when it sends a site.

## 0.15.2 · 2026-12-25

A reliability release: what comes into FormPublisher, what goes into a prepared folder, and what the app tells you about both.

### Changed

- Hidden files and folders, such as `.env` or an editor's folder, are left out of an import, a build and the host folders. `.well-known`, `.nojekyll` and `.htaccess` are kept. The message after an import names what was left out. If an older build still holds hidden files, the Static zip host says so: build the site again.
- Import from FormWeb imports the project that is open in FormWeb. Other saved projects are still listed, and the list says to open them in FormWeb first, because FormWeb checks page passwords only for the open one. `import-formweb --project` and the MCP tool refuse another project with the same advice.
- Opening a `.fweb` file says that page passwords set in FormWeb are not in it.
- A `.fweb` project with several languages brings all of them. Import it again to add the missing pages to a site you already have.

### Fixed

- Verify no longer fails a prepared folder because you added files to it, such as a `CNAME` or the git repository the GitHub Pages steps make. It lists the files you added; a changed or missing file still fails.
- Preparing again no longer deletes your own files in the old folder. A folder that holds any goes to the trash, where you can restore it, and the sheet says so.
- On nginx, a redirect for a whole folder, such as `/blog/*`, no longer hides the pages the site still has there. Prepare the nginx folder again if your site has such a redirect.
- When FormWeb refuses an export, its own reason is shown instead of a bare status number.
- With no project open in FormWeb, Import from FormWeb says so instead of offering a row without a name.
- The checks for links and form fields without a name no longer stop at a hidden element whose end tag is missing.
- A deep check that could not start, for example without Chrome, is no longer listed as run in the results or in `publish.json`.

## 0.15.1 · 2026-12-23

A small fix release.

### Fixed

- Right-clicking the window, or the site shown in the preview, no longer opens the browser's menu (Back, Refresh, Save as, Print). Text fields and the terminal keep Cut, Copy and Paste. A site you open with Open in browser keeps the browser's menu.

## 0.15.0 · 2026-12-21

The agent dock's tour shows once, Preferences moves where you want it, and every Form app now starts its MCP server with the same words.

### Added

- Preferences > Agents, with Show agent dock tour again.
- Preferences moves by its title and opens where you left it. Ctrl or Cmd with comma closes it as well as opens it, and in a narrow window its tabs shrink to icons.
- The edge of Home's side panel takes the arrow keys, and a double-click puts the panel back to its first width. A row under Agents opens the agent dock.
- `run mcp`: `./formpublisher run mcp`, and `formpublisher-engine run mcp` in an installed app, start the MCP server. `mcp` alone still works, and `run mcp --check` prints the server's name, version and number of tools.
- The line under a provider key shows the key's last four characters.

### Changed

- The settings button is the family's solid gear.
- Opening Preferences no longer asks the system password store about your provider keys. A key is read only when it is used.

### Fixed

- The agent dock's tour came back after an update, on another port, or when the dock was closed half way. It now shows once.
- The theme, the panel sizes and the dock's layout are kept when FormPublisher has to start on another port.
- On Windows, two ways a start could hang are closed. The engine no longer asks a Windows service (WMI) that may never answer, and nothing it loads or starts can wait on the pipe to its window, which stopped FormWav on one PC. Neither was reported for FormPublisher. The engine's log says where a slow start hangs.

## 0.14.1 · 2026-12-16

A small fix release.

### Fixed

- The Android app builds again: the build fetches Python's Android runtime from Google's mirror when Maven Central turns it away, and checks it against a pinned fingerprint.
- The Android build's notices step no longer stops on a clean machine with "No module named 'packaging'".

## 0.14.0 · 2026-12-15

### Added

- FormPublisher for Android, on Android 14 and newer (64-bit Arm): the same window and engine as the desktop app, laid out for a desktop-class window with a mouse, a tablet or a phone, with the whole menu row on every form factor. Open or share a `.zip`, `.fweb` or `.fpub` to FormPublisher to import it, and downloads go through Android's save sheet. Terminal tabs, deep checks and Open Folder stay on the desktop and say so.
- On Android the agent dock has a Termux agents tab: Claude Code, Codex, OpenCode and Grok Build run inside Termux, and the tab lists the ones Termux has or shows the two setup steps. An Ollama tab reaches Ollama by its address.
- Preferences > Providers: OpenCode, OpenCode Go, Anthropic, OpenAI, xAI, Google, OpenRouter, Ollama, LM Studio and your own OpenAI-compatible addresses, each with its model (typed or picked from List Models) and its key.
- The Assistant, a tab of the agent dock and View > Assistant: ask in words and it runs FormPublisher's own commands through the provider you chose. It is off until you turn it on in Preferences > Providers.
- OpenCode and Ollama in the agent dock, its More agents menu and the Install commands. An OpenCode tab reaches FormPublisher's tools; an Ollama tab runs the model chosen for Ollama in Preferences. `./formpublisher agents install` sets up OpenCode too.
- On Linux and Windows FormPublisher draws its own titlebar with the menus, the site's name, minimise, maximise or restore and close, drag, double-click and resize edges. On Linux, Use the Desktop's Titlebar (Preferences > General and View) gives the titlebar back to your desktop.
- The new words are in all 26 languages.

### Changed

- Grok is shown as Grok Build.
- Signing keys and provider keys are kept in the system password store, or, where there is none, in an encrypted file readable only by you whose key is kept apart from it. A key from an earlier version kept as a plain `.pem` file is sealed and the plain file removed. The Signing keys panel says Encrypted file where it said Private file.
- On macOS the menus are always in the menu bar at the top of the screen; Menus in Window is gone.

### Fixed

- A key store that cannot be opened is reported with its reason and is never read as empty or overwritten.
- Not run for this version: the Android app was not built or run on a device here, the titlebar was not tried on a real Linux or Windows desktop, and no language model was called with a key.

## 0.13.0 · 2026-12-11

### Added

- Grok (xAI's `grok`, Grok Build) is the fifth agent program in the dock, beside Claude Code, Codex, Cursor and Antigravity. Its tab reaches FormPublisher's tools through a `.mcp.json` in the tab's own folder, readable only by you and removed with the tab. `FORMPUBLISHER_GROK_BIN` points at it.
- Install buttons: a program that is not on this computer gets an Install button in the dock's More agents menu (and in Claude Code's note). One click opens a tab titled "Install [Program]" that shows the maker's own install command and runs it, PowerShell on Windows and your shell elsewhere; when it ends, the dock finds the program and opens it. The command palette has Install Claude Code, Install Codex, Install Cursor, Install Antigravity and Install Grok.
- The dock opens on Claude Code when it is installed and there is no tab yet. The dock is the family's module 2.3.1, and the agent finder is 1.2.0.
- 26 themes: the family's set. New are FORM-DARK, AMOLED Black (true black on every surface), Paper, Mist, Sage and Blossom (light), Graphite, Dusk, Fjord, Aurora and Cocoa. New users start in FORM-DARK with FormPublisher's green accent; if you chose a theme or an accent before, you keep it and can switch at any time in Preferences > Interface.
- Text on an accent-coloured fill is black or white, whichever reads better on the accent you chose.
- Interface size in Preferences > Interface: 75, 90, 100, 110, 125 or 150%, or any size from 50 to 200%. View has Zoom In, Zoom Out and Actual Size, with Ctrl or Cmd and =, - and 0. In the desktop app it is the window's own zoom, kept and applied before the window first shows, so text stays sharp.
- Linux AppImage: on its first start it adds FormPublisher to your applications menu, with its icons, and says so once with a Remove button. Preferences > General has the switch Add to the applications menu (AppImage) to turn it off or on at any time. deb and rpm installs keep their own entry.
- The new words are in all 26 languages.

### Fixed

- Linux AppImage no longer crashes at start on Wayland desktops; it uses the system's Wayland libraries when present; FORMPUBLISHER_BUNDLED_WAYLAND=1 keeps the AppImage's own copies; deb, rpm and Flatpak are not affected.
- Windows: the installer ends a running `formpublisher-engine.exe` before it replaces or removes its files, so installing over an open copy no longer stops with an error.
- Windows: an agent tab whose program starts through the command interpreter no longer fails on a space in your user folder or a special character in your request. Paths fall back to their short names, Claude Code's settings file is named relative to its folder, Codex's settings carry no double quotes, and a first request the command interpreter would change is pasted into the tab once it is ready instead of being refused.
- Windows: the terminal tab starts your shell when `COMSPEC` is quoted, holds spaces or names a missing file, falling back to Windows PowerShell and then the command prompt.
- The dock's ask line hands a request of several lines to a running Claude Code tab as one message. Before, each line break was typed as Enter.
- Not run for this version: the offline demo's data in `demo/data` was not generated again; the desktop shell on macOS, Windows or a Wayland desktop; real installs of the five agent programs.

## 0.12.0 · 2026-11-30

- A menu that is longer than the room under the menu bar now opens just under its menu name, is at most three quarters of the window tall and scrolls the rest. Before, it kept a minimum height of 160 pixels and could run past the bottom of a short window.
- Submenus open beside their row and never above the menu bar's bottom edge. Before, a long submenu was pushed up to the top of the window, over the menu bar.
- A menu cut off this way shows a soft fade and a small pill with a down arrow at its bottom while more rows are below. Both fade out at the last row and come back when you scroll up; a menu that fits shows nothing.
- The Problems filter menu keeps under the menu bar in a short window, takes the same cap and shows the same hint. Before, when it flipped above its button it could cover the menu bar.
- Preferences > About ends with Third-party notices: the full licence text of every component FormPublisher ships, read the first time you open it.
- Agent tabs start their programs through the Form family's finder 1.1.0, which follows npm, pnpm and bun `.cmd` shims on Windows.
- Not run for this version: the offline demo's data in `demo/data` was not generated again; the menus were not tried in the desktop shell, on macOS or on Windows.

## 0.11.1 · 2026-11-29

- Prepare for GitHub Pages writes every redirect page inside the prepared folder. A redirect whose old address holds a `.` or `..` segment, a backslash, a colon in a segment or a control character, or whose target holds a control character, is skipped with a warning instead of written as a page.
- Header rules from `publish.json` are checked before any host file is written. A header name must be a valid HTTP header name, a value may not hold line breaks or other control characters, and a rule's path may not hold spaces. Anything else is skipped with a warning on every host, and the two new warnings are in all 26 languages.
- The nginx config keeps each header as one quoted string: a backslash in a value is escaped as well as a double quote, and a header name with characters other than letters, digits, `-` and `_` is written quoted.
- On Windows, an agent tab started from an npm `.cmd` shim now runs the shim's own program directly, so a prompt reaches the agent unchanged. When a `.cmd` or `.bat` file can only start through the command interpreter, a word holding `& | < > ^ ( ) ! %`, a double quote or a control character is refused with a message that suggests standard input or a file for long text.
- Not run for this version: the offline demo's data in `demo/data` was not generated again; the deep check tier; a real `nginx -t`; the desktop shell; macOS and Windows.

## 0.11.0 · 2026-11-23

- FormPublisher has a full test suite and a runner. `./formpublisher test` runs two layers: interface logic (vitest with happy-dom, `frontend/tests/unit`) and the engine (pytest against the real FastAPI app, `backend/tests`). `./formpublisher test unit` or `./formpublisher test engine` runs one. `docs/TESTING.md` says how to run them and what a test must do to be accepted.
- 1,008 new cases run the app and check what a user or a calling program would notice: every static check on hand-made sites, `.fpub` packages read back and tampered ones refused, what each host target writes judged by that host's own format, zip intake refusals, the trash and revisions byte for byte, keys never returned in full, every write route refused without the window key, the command line and the MCP server, and views mounted in a document. With the 30 cases that were already here, 1,038 pass; 8 older cases are skipped where `formweb-core` is not built.
- No app code changed. Where a test showed the app to be wrong, the test stays as a strict expected failure whose reason starts with `DEFECT:`. There are 3 such cases: two redirects that differ only by a trailing slash write `location = /old` twice, which nginx rejects; a redirect whose target has its own query is skipped with a warning, although the manual says nginx keeps the query unless the target has its own; and the MCP server on stdio sends no answer to a line that is not JSON, where JSON-RPC 2.0 asks for a parse error (-32700). `git grep -n "DEFECT:" backend/tests frontend/tests` lists them.
- CI's job `tests` runs the interface tests after the engine tests.
- Not run for this version: the offline demo's data in `demo/data` was not generated again and still says 0.10.1; the deep check tier, which needs a browser; a real `nginx -t` (nginx was not installed, an independent reader and a stand-in program checked the syntax rules); compiling `.fweb` projects (`formweb-core` was not built); the Rust tests under `vendor/formweb-native`, which are FormWeb's and outside the runner; the desktop shell; macOS and Windows.

## 0.10.1 · 2026-11-22

- The documents say what 0.10.0 does:
  - the README's "Everything in the box" names the templates, the hosting guide and the agents' counts;
  - SECURITY names 0.10.x as supported and describes the window key;
  - the wiki gains Templates and Hosting pages, and Releasing follows the FormCompiler path.
- NOTICE lists every package that ships, with the version in the lock files and the frozen engine, and one row for each direct Rust crate.
- The pictures in the README and the manual show the window as it is now: the green accent, the family dropdowns, Templates on Home.
- Preferences: the FormWeb address row (the field, Save, Test) sits on one line again.
- The engine no longer carries the test tools when it is frozen from a venv that also holds them.

## 0.10.0 · 2026-11-22

- Eight whole sites to start from, up from three. FormWeb 0.28.0 adds a business, a portfolio, a blog, an event and a shop window. Each card shows its site type, and chips filter the list by type.
- Templates come from a fixed release of formai-templates (v0.2.0), not from its main branch, and a preview shows only when its SHA-256 matches the index.
- Forms that work on a static host. A form with nowhere to send its data is now an error that names the new Forms part of the hosting guide. A form posting to Netlify Forms or to a form service passes. Prepare says what a Netlify form needs on each host.
- A live-site check, in Publish, on the command line (`live-check`) and as the `check_live_site` tool. After you deploy, it reads your own public address only when you press the button and confirm. It reports whether the bare name and `www` answer, whether the certificate is valid and not near its end, whether http goes to https, whether the redirects hold, whether a missing page gets 404, and whether the files online are this build. It uploads nothing.
- The hosting guide gains an "Analytics and search engines" part. If your site carries an analytics snippet, the checks make sure it is on every page. FormPublisher adds no analytics and sends nothing.
- The guide's host details were read again from each host's page:
  - deploying to Netlify or Vercel without an account;
  - GitHub's domain verification;
  - Let's Encrypt certificates getting shorter in 2027 and 2028;
  - Cloudflare's limits;
  - Node.js 22.13 or later.
- The GitHub Pages workflow uses the current action versions and keeps dotfiles such as `.well-known/`. Each deploy command names the major version it was checked with (`netlify-cli@27`, `wrangler@4`, `vercel@66`).
- The check messages, Prepare notes and live-check findings are translated in all 26 languages, including the check messages added in 0.9.0, which showed in English before.
- The README says plainly what FormPublisher and FormWeb do not do.
- The Intel Mac build works again. The engine now carries the OpenSSL that cryptography was built against, instead of Python's older copy. The 0.9.0 build stopped at the engine's self-check with "Symbol not found: _SSL_get0_group_name".

## 0.9.0 · 2026-11-22

- The checks cover what Wix and Squarespace set up for you for search and sharing. A page needs one canonical link with a full address, and Open Graph's four tags (`og:title`, `og:type`, `og:image`, `og:url`) so links to it show a preview. Structured data must parse. Every language version must list the others and be listed back. The site needs a favicon and a 404 page.
- Accessibility in the files: a link with nothing a screen reader can announce, and a form field with no label, are warnings (WCAG 2.2).
- The deep check measures text contrast in the browser. Text below 4.5:1 (3:1 for large text) is a warning that names the worst three, with their colours. Text over an image, a gradient or moving content is counted as not measured rather than guessed.
- The deep check reports the largest contentful paint for each route and width beside the layout shift. LCP over 2.5 s is a warning and over 4 s an error. These are lab values from your computer with the CPU and network slowed. INP needs a real visitor and is not measured.
- The Checks view, `check` and the `run_checks` and `get_checks` tools show LCP and CLS for each route and width.
- Prepare for Cloudflare Pages warns past its limits for `_headers`: 100 rules, 2,000 characters a line.
- Each check names the page its rule comes from, in the manual's Checks section.

## 0.8.0 · 2026-11-22

- Agents can do everything the window does. Seven new MCP tools and commands: `list_keys`, `receive_status`, `inspect_build`, `compare_builds`, `reproduce_build`, `verify_prepared` and `preview_site`. On the command line they are `keys`, `receive-status`, `inspect`, `compare`, `reproduce`, `verify-prepared` and `preview`.
- Each tool says what it may change. It either reads only, writes only in FormPublisher's own data folder, or writes to a path you name. Each tool now also describes its parameters to agents.
- The list of tools and commands is generated into `docs/mcp-tools.json`, and the documents take their counts from it: 29 tools and 27 commands.
- An installed FormPublisher can add itself to your agents. Run its engine program with `agents install` (the manual gives the path on each system) and Claude Code, Codex, Cursor and Antigravity get its tools.
- Antigravity joins Claude Code, Codex and Cursor in `agents install` and `agents status`.
- The repository's agent settings start FormPublisher's MCP server on Windows too.
- The server follows MCP revision 2026-07-28 and still answers older clients.

## 0.7.0 · 2026-11-22

- FormPublisher looks like the rest of the FormAI family. Its accent is green; if you picked your own accent, it is kept. Orange is still offered. Text on the accent and accent-coloured text on the light themes are drawn in an ink that stays readable.
- Every chooser is the family's dropdown, with full keyboard use, and menus show shortcuts as key caps.
- Lists are cards, and the current item glows. The routes column, the inspector and the bottom panel can be resized by dragging or with the keyboard, and they remember their size. The routes column folds to a narrow strip of thumbnails.
- Signing keys and the deep check's browser have their own panels in Preferences. The Package sheet only chooses a key, and Manage keys opens the panel. Advice that names a setting opens Preferences at it.
- The agent dock: View, Agent Dock (Cmd or Ctrl+J) opens a terminal panel at the bottom of the window, which can move to the right. It has a shell, and a tab for each of Claude Code, Codex, Cursor and Antigravity that is on your computer. It finds them even when the app was started from the Finder or the Start menu. The line under the tabs hands a request to Claude Code. Each agent tab can use FormPublisher's tools with a key of its own, and the key ends when the tab closes.
- The splash stays in front of other windows while it shows.
- Nothing that flashed or jumped when lists refreshed still does: the builds compare, the FormWeb project list and the bottom panel keep their content and update in place.

## 0.6.0 · 2026-11-22

- Only the FormPublisher window, its command line and its MCP server can change anything. Every request that changes something needs a key the engine makes at each start; reads work as before, and FormWeb's Send to FormPublisher keeps its own rule. A site you preview cannot reach the app.
- In the desktop app only the engine's own address may use the app's system functions, and the window is served with a content security policy.
- Signing keys are kept in your system's password store (macOS Keychain, Windows Credential Manager, the Secret Service on Linux). The store is opened only to create, sign, export, import or remove a key; listing keys never touches it. Where there is no store, the secret is a file only you can read. Keys from earlier versions move over the first time they are used.
- Removing a key removes its secret. Trash keeps only the public half, and a key restored from Trash can verify but not sign.
- Export and Import in the Package sheet, and `keys --export` and `keys --import` on the command line: a key leaves as a PEM file encrypted with a passphrase you choose, and comes back from one. Agents have no tool for either.
- Verify tells you who signed. A signature made with one of your keys says so with the key's name. A valid signature from a key you do not have is a warning, "Signed by a key you do not have", in the window, on the command line (which then exits 1 unless `--allow-unknown`) and in the MCP tool's answer (`known`).
- Preview and Problems each say in one line that previewing and the deep check load what the site itself loads from other hosts. FormPublisher sends nothing of its own.
- The engine's test suite cannot find or start an agent program and never touches your real home folder or password store.

## 0.5.0 · 2026-11-22

- The desktop app's engine starts and ends with its window on every system. On Windows the shell holds the engine in a job object, so ending the app by any means ends the engine; everywhere the engine also watches the app that started it and leaves within about two seconds of it going. An engine left running by an earlier copy is ended and replaced, never reused.
- When the engine cannot start, the app says why: missing from the install, could not be started, stopped with its exit code, no answer in 90 seconds, or another version answering. The message carries the engine's last lines and the path of its log.
- The engine keeps a log, `logs/engine.log` in the data folder (1 MB, three older files kept), and an unexpected error names that file.
- The engine is frozen as a folder inside the app instead of one file that unpacked itself at every launch, and on Windows it has no console window. On macOS every program file in that folder is signed with the app.
- Deep checks work in the installed app, with the Chrome or Edge you already have. Nothing is downloaded. A deep check that fails now shows an error in Problems with the reason, instead of ending as if it had passed.
- Help, Documentation opens the manual that ships inside the app, in the window, with the network off too. The Open the manual step of an error opens it at that error's row.
- The same build every time: the engine's Python packages, PyInstaller among them, install from a lock file with hashes; the Rust compiler is pinned at 1.97.0; Node 22.12 is the one minimum named everywhere.
- The Intel Mac build says it needs macOS 14 (Apple silicon stays at 13).
- `formpublisher_oc_install.bat` stops with a message when the FormWeb core cannot be built.
- CI also type-checks the desktop shell on Windows and macOS, checks that every language has every string, and checks the lock files.

## 0.4.1 · 2026-11-22

- The window text that 0.4.0 added in English only is now in all 26 languages: Templates (its title, the intro, Get the templates and Check again, the kept-list line with its date and counts, Start a site from this, the line a template without a description shows, the result and the two buttons after a start, the note on how to open the project in FormWeb), Start from a Template in File and on Home, Host It Yourself in Help, What to do with this folder on each prepared host and the line beside it, and the 18 messages the templates flow can raise (the index could not be read, a size or SHA-256 that does not match, a folder that does not exist, and the rest). Each translation follows the wording of its language's earlier files, es-MX and fr-CA with theirs. Product names, file names and commands stay as written. Nobody who speaks these languages has read the 25 new translations; they were written and checked for placeholders and length, and the FormWeb menu names inside a sentence (File, Import .fweb or .fpub file) are those of FormWeb's own translations.
- The Host it yourself guide, `docs/HOSTING.md`, stays in English, in the window as in the file. The sheet's title, its Close button and a one-line note beside Close that says so ("The guide is in English.") are translated; in English the note is not shown.
- The kept-list line writes its date in the window's language (it followed the system's before) and writes it again when the language changes, and the sheet says "1 whole site", "1 more is a part ..." and "1 file" in the singular, where it said "1 whole sites", "1 more are parts ..." and "1 files".
- A language switch holds the Templates sheet still up and down: the intro, the status line and the result line keep the room of the longest text in any of the 26 languages, and the note under What to do with this folder in Publish wraps over two lines where it used to be cut off with an ellipsis (it was cut in English too). Still open, by the same decision as the toolbar in 0.3.3: in the Templates sheet the status text starts where Get the templates ends, and Publish it follows the width of Edit in FormWeb, so both move sideways by a few pixels at a switch. The sheet is modal and covers the window's controls, so the switch was tried by script, not by hand.
- A template's name, licence and credit come from the repository and are shown as written; its description too when the repository gives one.

## 0.4.0 · 2026-11-22

- Templates to start a site from. Templates (File, Home) lists FormWeb's whole-site templates from the public formai-templates repository, read only when you press Get the templates and kept with its date (Check again reads it anew). Start a site from this downloads that one file, keeps it only when its size and SHA-256 match the index, opens it with the FormWeb core and writes a FormWeb project into a folder you choose; then Edit in FormWeb or Publish it. Sections, components and the library starter are parts for FormWeb's own library and are not offered as a whole site. `templates` and `start` on the command line, `list_templates` and `start_from_template` over MCP.
- Host it yourself: `docs/HOSTING.md`, also in the window (Help, and What to do with this folder on each prepared host), takes each of the six prepared folders to your own host: what you need, the steps, your domain's DNS records, HTTPS and updating later. You pay your host and your domain; nothing to FormPublisher.
- A test suite: `backend/tests` (pytest, 38 tests) covers opening each kind of site, the checks, packaging and signatures, the six host folders, the receive endpoint, the MCP tools and the templates, and CI runs it on pull requests and on `main`.
- The vendored FormWeb core says what it is: the 0.27.0 release (the same source it already was), so packages built from `.fweb` projects record FormWeb 0.27.0.
- The README says what FormPublisher is and what it does not do (no hosting, no editor of its own, no shop or forms backend).

## 0.3.4 · 2026-11-21

- The desktop build runs the same Tauri command line every time. `@tauri-apps/cli` is pinned to 2.12.5 in `frontend/package.json` and its lock file, the release of the `tauri` crate in `src-tauri/Cargo.lock`, and `build_app` and `build_app.bat` run that copy from `frontend/node_modules` instead of fetching whatever `@tauri-apps/cli@2` is newest with `npx`. A checkout whose `frontend/node_modules` was installed before this installs it first. `@tauri-apps/api` stays at 2.12.1, on the same minor line as the crate.
- `build_app.bat` stops with a plain message and exit code 1 when the install of the engine or of the window fails, instead of going on to a build that cannot succeed.
- The FormWeb engine crates stay vendored at 0.21.2. FormWeb 0.27.0's engine crates are the same source, only the version number differs, so `.fweb` projects saved by FormWeb 0.27.0, in both file versions, open here with nothing lost and to the same files as FormWeb's own 0.27.0 engine makes. Export zips and publication folders are read as files and do not touch the crates. One label differs: a package built from a `.fweb` project records FormWeb 0.21.2 as its engine, the version of the vendored copy.

## 0.3.3 · 2026-11-15

- The demos update in place. Opening a demo whose bundled site changed since you first opened it adds the new version as a revision of the same site, so the corrected credits in Lowlight and Looking Back reach a data folder written by 0.3.0 without removing anything. A demo you have built or prepared a host folder for is left as it is, and opening a demo that has not changed adds nothing.
- An old FormWeb site is adopted. A site imported by 0.3.0 or earlier is keyed by FormWeb's address; the first time its project arrives (Import, Send or the inbox), the project's revision is added to that site, which keeps its revisions, checks and builds. This happens only when exactly one old site has the project's name; with two or more, or none, a new site is made and nothing is moved.
- Import from FormWeb offers FormWeb's saved projects. When FormWeb has saved projects, a short list shows them, the open site first, and each lands on the same site as that project's Send. FormPublisher only reads FormWeb (`GET /api/projects` and `GET /api/projects/[id]/file`), never opens anything in it and never calls `/api/load`. The command line (`formweb-projects`, `import-formweb --project ID`) and the MCP server (`list_formweb_projects`, and `project` on `import_formweb_current`) do the same.
- The tooltip of a row in Problems shows the translated message and fix, as the panel does, in all 26 languages.
- A build made before any check ran says so: `publish.json` records `"checks": null` instead of a clean "0 errors, 0 warnings", and the offline demo's package manifest shows "Not run". Builds written by 0.3.2 or earlier, with an empty list of tiers, are read the same way.
- `external.request` gives one warning per remote address instead of one per reference, on the first page that uses it, with the number of references and the pages that use it. FormWeb's product-site starter went from 129 warnings to 84 and no reference is lost.
- Changing the language no longer moves Preferences (each row keeps the height of its longest hint, and Done keeps its width), the hint strip of the quick tour (its counter, title and buttons keep their widths) or the width of the menubar, so the title row stays still. Still open, by decision: the toolbar above the preview shifts sideways once at the moment you pick a new language, because every control takes the width of the labels in the language shown. Keeping it still needs every control sized for the widest of the 26 languages, which narrows the English route field from 294 to 177 px and widens Zoom, Publish and Package; the same approach was tried in 0.2.8 and not kept, and a version of it is saved in case the owner chooses it. The menu buttons in the title bar still move slightly at a switch (reserving each slot would make the English menubar about 1.8 times wider), and the bottom Checks panel and the count in the routes strip shift a little.
- The three FormWeb demo sites are exported with FormWeb 0.21.2's site runtime, and the vendored FormWeb core is the 0.21.2 release: orbit-style components keep a poster for each instance, a chosen tab or filter chip can have its own look, counters keep their width while counting, and a site search starts from `?q=`. A site that uses none of these exports as before.
- The documentation pictures that showed the old menubar (Checks, Preview and the notice action, in dark and light) are retaken.
- The new and changed labels are in all 26 languages.

## 0.3.2 · 2026-11-15

- Every FormPublisher icon is GPL-3.0-only, including the four copies of the mark in the offline demo, which `NOTICE.md` and `demo/MEDIA.md` listed as Apache-2.0.

## 0.3.1 · 2026-11-15

- A new check, `forms.local-address` (a warning): a form whose action goes to this computer or the local network (`localhost`, a `.local` name, a private or loopback address) or into FormWeb's own `/api/forms/` route will not send once the site is published, because nothing answers there. The message names the page and the address and says how to fix it in FormWeb: give the form a scripted reply, or point its action at a form service on the web. Forms with no action, and forms that post to a service on the web, are not reported.
- Import from FormWeb lands on the same site as Send to FormPublisher. One FormWeb project is now one site here, in any order: Send then Import, Import then Send, or a site that arrived through the inbox and is then imported. A second arrival adds a revision, and the notice says "Added a revision to" the site's name instead of "Imported". Sites you imported with 0.3.0 or earlier keep working as they are and are not merged; the next Import of the same project makes its own site, and you can remove the old one from Home.
- The credits shown inside the Lowlight and Looking Back demo sites match the records: the Hubble Ultra Deep Field carries its CC BY 4.0 credit, and Looking Back's picture credits read as their sources state them.
- `NOTICE.md` and `demo/MEDIA.md` record every demo picture at its source. The Hubble Ultra Deep Field is now listed under CC BY 4.0 with the credit "NASA, ESA, and S. Beckwith (STScI) and the HUDF Team" (it was listed as public domain); the NASA pictures carry the credit line their source pages state; the sample's own pictures are recorded as the owner's work under Apache-2.0.
- `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md` and `SECURITY.md` are in the shape the other Form apps use, and the README links them.
- The FormWeb engine crates stay vendored at 0.21.0.
- The new and changed labels are in all 26 languages.

## 0.3.0 · 2026-11-15

- Home has a new layout: a side panel with Start, Recent sites, Builds and Trash (the last two with a count) and the three ways to import, and a Demos row on Start. A site that arrives while Home is open no longer pushes the cards around: a note says that it arrived and Show brings it in. Deleting a build or emptying the trash asks in a row inside Home instead of a dialog over it.
- Four demo sites open from Home, from Help > Demos and from the command palette: Lowlight, Looking Back and Harbour Ferries, the three demo sites FormWeb ships, and Northwind Notes, the sample with problems for the checks to find. `NOTICE.md` and `demo/MEDIA.md` list every picture and font in them with its source and licence.
- The menubar has a Window menu (Minimize, Maximize, Full Screen), Home is the first item of File, and every menu works from the keyboard: F10 or Alt, the arrow keys, Home and End, Escape, and typing the start of an item's name. On macOS, View > Menus in Window keeps the menus in the window from the next start.
- Preferences is one scrolling page with a rail of its sections beside it. Each section folds, and the rail collapses to icons.
- macOS: the title row drags the window, and the close, minimize and zoom buttons sit in that row with room of their own.
- The live checks no longer report a layout shift or a sideways overflow that the preview itself caused. Switching Device on a finished site used to mark every route with `live.cls`. A page's own shifts and overflow are still found.
- With FormWeb 0.21.0: a `.fweb` project opened here gives the same not-found page as FormWeb's own export, so its pictures and fonts load at any missing address. A site whose address has a folder in it (`https://example.org/shop/`, a GitHub project page, a FormWeb publication folder) no longer gets false missing-file, broken-link and sitemap findings, and its not-found page is styled in the preview. The inspector names FormWeb as the source of a site sent from FormWeb.
- Fifteen fixes from a review of the whole app. Among them: a zip with a file and a folder of one name is refused with a clear message instead of an error 500; importing the open site again, or Reload Routes, no longer empties the routes strip; Builds and Trash hold still on a language switch and their tables scroll in a narrow window; dialogs and Preferences fit a narrow window; `formpublisher.bat` passes every argument; the command line survives a closed pipe; the desktop build checks the engine inside the finished macOS app.
- The splash shows the app icon.
- The manual says how to open a macOS build that is signed but not notarized.
- The FormWeb engine crates are vendored at 0.21.0.
- The new and changed labels are in all 26 languages.

## 0.2.8 · 2026-11-11

- The toolbar's dropdowns start at their final width in every language, so the first pick after starting in German, for example, no longer moves the toolbar.
- In the narrowest toolbar the device dropdown is only as wide as its preset names, and Custom shows a short word where its full name is long (German "Andere"). The tooltip names the full device.
- A second FormPublisher engine, such as the desktop app next to a command-line engine, now serves its previews on a free port of its own instead of reaching the first engine's site. `/api/health` and `engine.json` report the port as `hostPort`.
- The desktop app was built and run on Linux: the in-window menus, the toolbar and the Problems filter match the browser.
- The FormWeb engine crates are vendored at 0.20.8.
- The new label is in all 26 languages.

## 0.2.7 · 2026-11-11

- Where the Problems filters cannot share one row even with "All", they give way to a single funnel button. A dot shows when a filter is active, the tooltip names both choices, and its menu sets severity and tier by mouse or keyboard. The bar is one row in every language and size.
- Choosing a language in Preferences changes the open window at once instead of reloading it. The open site, the selected route, the panel, the preview, open dialogs and typed text stay as they are.
- In the Linux desktop shell (WebKitGTK) the toolbar stays on one row with whole values in German at every width; it used to push Package off the row at 1440 and 760 px.
- The FormWeb engine crates are vendored at 0.20.7.
- The new and changed labels are in all 26 languages.

## 0.2.6 · 2026-11-11

- The toolbar's dropdowns show their whole value at every window width, also between 1240 and 1400 px where they used to be cut off, and choosing another option no longer moves anything in the toolbar.
- In a narrow window the Problems filters show "All" instead of "All severities" and "All tiers" when that keeps the bar on one row (the full name stays in the tooltip). Where the other options are still too wide, as in German, Finnish and Russian at 760 px, the filters keep their own row.
- The FormWeb engine crates are vendored at 0.20.6.
- The new label is in all 26 languages.

## 0.2.5 · 2026-11-11

- In narrow windows the bottom panel's tabs show an icon and their count instead of a cut-off name, and the name stays in the tooltip and for screen readers.
- The toolbar's selects show their whole value at 1100 and 760 px wide. When room runs out, the route field turns into an icon that opens over the toolbar, and the selects show a short form of their value ("Auto" for "Theme: Auto").
- The Problems filters keep their whole value in narrow windows, moving to their own row when needed.
- Save as .fpub in the builds library names the file `SITE-BUILD.fpub`, as the engine and the command line do.
- The FormWeb engine crates are vendored at 0.20.5.

## 0.2.4 · 2026-11-11

- Save any build as one `.fpub` file, from the builds library, the command line (`fpub`), the MCP server (`save_fpub`) or the API, and open it on another computer with Open, drop or import. It comes back as the same site and build, with its signature checked. Saving the same build twice gives the same file. The manual describes the format.
- FormWeb 0.20.4 opens a `.fpub` made from a FormWeb site as a project, so `.fweb` and `.fpub` are accepted in both apps.
- The publish sheet keeps each host's last verify result, with its time, until you prepare that host again, also after a restart.
- The toolbar and the Problems bar keep every action in view in narrow windows: below about 1240 px Publish and Package show only their icons (their names stay in the tooltip and for screen readers), so nothing is cut off at 1100 x 800 or 760 x 640. The window was also checked in all 26 languages at those two sizes.
- On Windows, `formpublisher.bat vendor --check`, `agents sync --check`, `run`, `cli` and `mcp` pass their arguments again, and boot, desktop dev and the engine starter stop with a clear line when Node, Python or the desktop tools are missing. Found by running every launcher under Wine.
- The FormWeb engine crates are vendored at 0.20.4.
- Every new string is in all 26 languages.

## 0.2.3 · 2026-11-11

- The window was checked in all 26 languages on every main screen. The one word still in English, the "Static zip" host name, now translates; Netlify, Cloudflare Pages, Vercel, GitHub Pages and nginx stay as written.
- The publish sheet no longer jumps by a few pixels while its host cards fill in.
- `formpublisher.bat doctor` on Windows now shows the vendor line correctly. Running the Windows scripts under Wine found three problems in last release's doctor line, which had only been checked by reading.
- The FormWeb engine crates are vendored at 0.20.3.
- Every new string is in all 26 languages.

## 0.2.2 · 2026-11-10

- Every word in the window translates: the signing-key list's "Choose a key" and "No keys yet", the build list's "No builds yet", the tour's step count, the home screen's FormWeb status and several labels and placeholders now follow your language. Names, paths, hashes and commands stay as written.
- `./formpublisher doctor` shows whether the bundled FormWeb engine code is in step, and `setup\install_compiler.bat` on Windows checks it before building, as the macOS and Linux script already did.
- The window was measured loading at two sizes, in both themes and two languages, and nothing moves.
- The FormWeb engine crates are vendored at 0.20.2.
- Every new string is in all 26 languages.

## 0.2.1 · 2026-11-10

- `nginx-check.sh` also checks the `listen` lines: after its first pass it runs `nginx -t` again with each listen line on a loopback port, so your own check is as strict as the app's. `NGINX_CHECK_PORT` sets the first port.
- `./formpublisher vendor --check` confirms that the bundled FormWeb engine code matches the version and contents recorded in `vendor/formweb-native/VENDOR.md`. The compiler setup and CI run it before building.
- On GitHub Pages, the folder-redirect note says that visitors with scripts turned off see the 404 page at those addresses.
- The FormWeb engine crates are vendored at 0.20.1.
- Every new string is in all 26 languages.

## 0.2.0 · 2026-11-10

The version moves to 0.2.0 rather than 0.1.10, to keep the Form family's one-digit patch number (FormWeb moves to 0.20.0 the same way).

- GitHub Pages redirect pages keep the visitor's query string and hash, so `/old?q=1#h` lands on `/docs?q=1#h`; without scripts they still redirect through their meta refresh.
- `nginx-check.sh` is executable, so `./nginx-check.sh` works as well as `sh nginx-check.sh`.
- The nginx check also checks the `listen` lines, on a free loopback port, so a bad listen parameter is caught; the prepare note says whether that ran.
- Verify reads in your language: problem rows, refusals and the nginx notes are translated into all 26 languages, with paths and nginx's own messages left as they are.
- The FormWeb engine crates are vendored at 0.20.0.
- Every new string is in all 26 languages.

## 0.1.9 · 2026-11-10

- The nginx folder carries `nginx-check.sh`, and Check the config now runs `sh nginx-check.sh`: it checks the config with `nginx -t` on a scratch copy, so it works without root or IPv6 and changes nothing in the folder.
- nginx redirects keep the query string, like every other target. Folders prepared for nginx by 0.1.8 need preparing again.
- The Publish sheet reads in your language: every host description, command label, note and warning is translated into all 26 languages.
- The GitHub Pages description says its 404 page also follows folder redirects.
- Checked on every target: redirects to other sites, and a GitHub Pages site whose export has no FormWeb model, which takes its address from the 404 page.
- The FormWeb engine crates are vendored at 0.19.9.

## 0.1.8 · 2026-11-10

- Restoring from the trash uses one dialog, Restore from the trash, which asks for a place, a passphrase or both at once and shows any refusal on the field it concerns.
- When something you asked for needs a build or site that is in the trash, the notice offers Restore: one click puts it back and tries again. If it cannot go back where it was, the Trash page opens with the reason.
- Where nginx is installed, preparing and verifying the nginx target run `nginx -t` on the config and show the result; a failing config makes verify fail with nginx's message. Folders prepared for nginx by 0.1.7 need preparing again, because the test wrapper changed.
- GitHub Pages now follows FormWeb's folder redirects (`/blog/*` to `/docs/:splat`) from its 404 page, and every GitHub Pages redirect respects a site served under a path such as `/repo`.
- The FormWeb engine crates are vendored at 0.19.8.
- Every new string is in all 26 languages.

## 0.1.7 · 2026-11-10

- A signing key in the trash whose record was lost or damaged can be restored again: FormPublisher rebuilds it from the key file, with the same id and fingerprint, and asks for the passphrase when the key is locked. The command line reads that passphrase from standard input with `--passphrase-stdin`.
- Some refusals now come with the next step beside them: Open the trash, Try again, Show the running check, Open the manual or Enter the passphrase.
- FormWeb's folder redirects (`/blog/*` to `/docs/:splat`) and its 404 page reach every publish target without hand edits; GitHub Pages, which has no server redirects, says it skipped them.
- Older FormWeb exports that keep their 404 page only at `404/index.html` now show it correctly at any missing address, in every target and in the preview site host.
- The FormWeb engine crates are vendored at 0.19.7.
- Every new string is in all 26 languages.

## 0.1.6 · 2026-11-10

- Every refusal from the engine now carries a stable code beside its message, such as `site-missing`, `passphrase-wrong` or `place-taken`, so scripts and agents can act on it without reading the text. The command line prints `error [code]: message`, agent tools say the same, and the manual lists every code.
- Trash: the Where does it go dialog checks a name before restoring and says what shape it needs, for builds, prepared folders, sites and keys alike, and the engine refuses the same names. A restored site that had lost its id takes its folder name.
- The preview site host shows a FormWeb site's own 404 page for a missing address; before, it showed a plain Not found because FormWeb keeps that page at `404/index.html`.
- Deep checks were compared with 0.1.3 on a site with redirects, clean addresses, a folder index and a custom 404 page: the same problems, summaries and thumbnails, and the site host answered every redirect and address the same.
- The FormWeb engine crates are vendored at 0.19.6.
- Every new string is in all 26 languages.

## 0.1.5 · 2026-11-10

- Trash: items removed by earlier releases can now be restored too. FormPublisher works out where each one came from (a prepared folder is prepared again from its build), and when it cannot tell, the Trash page asks where it goes. The command line takes `trash restore ENTRY --to PATH`; agents still restore only to places FormPublisher knows.
- Recent sites no longer jump when a site arrives from FormWeb while you are looking at them: a note says how many arrived, and Show puts them in order.
- Home now sits under the title bar, so the menus, theme and Preferences work while Home is open.
- Deep checks give the same problem ids on every run. A comparison with 0.1.3 on a site with real problems (a missing image, an external image, overflow on phones, a failing script and late images) found the same 18 problems.
- The FormWeb engine crates are vendored at 0.19.5.
- Every new string is in all 26 languages.

## 0.1.4 · 2026-11-10

- Trash: removed sites, builds, keys and prepared folders are listed on Home's Trash page and can be restored to where they were, deleted for good, or emptied at once. The command line gains `trash`, `trash restore`, `trash delete` and `trash empty --yes`; MCP gains `list_trash` and `restore_from_trash` (18 tools), and deleting stays a person's action.
- Keyboard shortcuts can be changed in the shortcuts dialog: press the new keys, see which command already uses them and replace or cancel, reset one or all. Menus, the command palette and the desktop app's native menus follow at once.
- Desktop app: Open Folder uses the system folder panel, and Reveal Site Folder opens the file manager, only for folders inside the data folder.
- FormPublisher writes `engine.json` in its data folder with the port it runs on, so FormWeb 0.19.4's Send to FormPublisher reaches it even when the desktop app had to use a port other than 8280.
- FormWeb's large-project `.fweb` files (version 2, a zip up to 512 MiB) import with the same checks as FormWeb's, streamed so no project sits in memory.
- Deep checks serve the site through the same host as Preview. The builds list now refreshes when a build is removed. The FormWeb engine crates are vendored at 0.19.4.
- Every new string is in all 26 languages.

## 0.1.3 · 2026-11-10

- Desktop: the app was compiled and run for the first time, on Linux, with its splash and the Start page and no white frame. The frozen engine carries `formweb-core` and the demo sample and checks for both before it is bundled. The shell prefers port 8280 so FormWeb's Send to FormPublisher reaches it (falling back to a free port) and stops its engine on exit and on terminate, interrupt and hangup signals. The macOS and Windows bundles are not yet built.
- Publish: prepared host folders leave out FormWeb's model files (`site.formweb.json`, `asset-access.json`) by default and each result says what was left out; the Publish sheet has a remembered "Keep FormWeb's model files" option, the command line `--include-model` and MCP `includeModel`. `site.zip` and `publish.json` are unchanged.
- Receive: two Preferences settings, off by default, run the static checks and a build on every site that arrives from FormWeb, after the receive has answered. An inbox zip that FormWeb wrote with its metadata file becomes a revision of the same site a live send would use.
- Revisions: Home's site cards and the site panel list each site's revisions and compare any two (files added, removed and changed, routes added and removed); the command line gains `revisions` and `diff`, and MCP `list_revisions` and `diff_revisions` (16 tools).
- The FormWeb engine crates are vendored at 0.19.3. `demo/tools` holds the scripts that draw the sample's pictures, build it and regenerate the demo data, and the demo data was regenerated with them.
- Every new string is in all 26 languages.

## 0.1.2 · 2026-11-10

- Publish: prepare a folder per host for Static zip, Netlify, Cloudflare Pages, Vercel, GitHub Pages and nginx from a build's own `site.zip`, with the redirects, headers and 404 rule each host expects and the exact commands to run. Verify checks a prepared folder against `publish.json` and a fresh prepare; Remove moves it to the trash. A host that cannot represent something (GitHub Pages redirects and headers) says so. Nothing is uploaded.
- Receive from FormWeb: `POST /api/receive/formweb` accepts a FormWeb export from this computer only, and an `inbox/` folder takes exports left while FormPublisher is closed. The window shows a toast with Open and the site appears in Recent.
- Agents: the command line gains `check`, `build`, `builds`, `sign`, `verify`, `keys`, `targets`, `prepare`, `prepared` and `receive-status`, and the MCP server grows to 14 tools covering the same ground, with the agent skills updated.
- Demo: Home's Demos row opens a bundled sample site with a short tour of Preview, Checks, Package and Publish, and `demo/index.html` runs the same walk-through offline from disk on data from real runs.
- A FormWeb 404 page exported as `404/index.html` counts as the site's 404 for every host; build ids are unique per site; the engine allows its own origin on any port; `.fweb` projects open through the vendored FormWeb 0.19.2 engine.
- Every new string is in all 26 languages.

## 0.1.1 · 2026-11-10

- Preview: the open site runs from its own local host exactly as a static host would serve it, at Desktop, Laptop, Tablet, Phone or a custom size, with zoom, a forced dark or light theme, reduced motion and a slow network, in frames that never blank between pages.
- Checks: a static pass over links, assets, redirects, sitemap and robots, titles and descriptions, images, headings, external requests and file sizes; live reports from the preview; and a deep run in your own Chrome at 1440 and 390 px under a 4x slower CPU and network, with thumbnails. Problems, Console and Network fill the bottom panel and the routes show their status.
- Packages: deterministic `site.zip` builds with a `publish.json` manifest, a reproduce check, Ed25519 keys with passphrases, signatures and verification, and a Builds page to inspect, compare, download and delete them.
- FormWeb `.fweb` projects open directly through `formweb-core`, built from the vendored FormWeb 0.19.1 engine with `./setup/install_compiler`.
- Every new string is in all 26 languages.

## 0.1.0 · 2026-11-09

The first release: FormPublisher opens what FormWeb makes and shows every route of it.

- **Import:** a FormWeb `site-export.zip`, a FormWeb publication folder, or the site open in a running FormWeb (read through its export, never changed), dropped on Home, picked from File, or sent from the command line or MCP. Archives unpack safely; importing the same source again adds a revision.
- **Window:** FormDeck's layout and look: Home with a drop zone, recent sites and trash; one tab per site; the routes strip; the stage; Problems, Console and Network panels; the inspector's Site group; and the status bar. 30 commands drive the menus (native on macOS), the command palette and the shortcuts. Preferences hold the language, theme, accent, density and FormWeb address. 26 languages. The dark and light marks swap with the theme.
- **Engine:** FastAPI on 127.0.0.1:8280 with a loopback guard, a live event socket, a CLI (`status`, `sites`, `import`, `import-formweb`, `routes`) and an MCP server with the same five tools.
- **Desktop:** a Tauri 2 shell with the splash and reveal from FormDeck; its first compile is the first desktop build.

- **Repository:** launchers `formpublisher`, `formpublisher_oc_install` and `build_app`, each with a `.bat` twin; `setup/lib.sh`, `setup/agents.py` and `setup/freeze_backend`; the license (GPL-3.0-only, Copyright 2026 NodeAgentc, Inc.), `.gitignore`, `.gitattributes` and `.editorconfig`.
- **Community:** `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `NOTICE.md`, `.github/CODEOWNERS` and a CI workflow with a `frontend` job (audit, type check, build) and an `engine` job (self check, compile, agent skills in step, shell syntax).
- **Agents:** `CLAUDE.md`, `AGENTS.md`, `.claude/settings.json` with attribution off, the `formpublisher-harness` and `formpublisher-skillset` skills mirrored to `.agents/skills`, and MCP wiring for Claude Code, Codex and Cursor.
- **Docs:** the README, a short manual in `docs/MANUAL.md` and the wiki in `.docs/wiki`.
- **Identity:** the FormPublisher icon set for the app, the README and the window.
- Ports and paths: engine 127.0.0.1:8280, interface 5280, preview 5281, data folder `~/FormPublisher` (`FORMPUBLISHER_HOME`).
- Not covered: device preview, checks, packaging, signing, publishing and the desktop build are in development.
