# FormPublisher

**Current version:** v0.14.1 · **Stack:** TypeScript and Vite (window), Python 3.12 and FastAPI (engine), Rust (Tauri 2 shell and the vendored FormWeb compiler `formweb-core`), Kotlin with Chaquopy (Android shell) · **Platforms:** macOS, Windows, Linux, web (browser from source), Android (in testing)

The Form family's site publisher. FormPublisher opens what FormWeb makes (a `site-export.zip`, a FormWeb publication folder, or the site currently open in a running FormWeb), lists its routes, and shows them in a FormDeck-style window with Home, tabs, a routes strip, an inspector and a status bar. It reads FormWeb and never changes it. It also starts a new site from a template, as a FormWeb project to edit in FormWeb, and reads a `.fweb` project or a `.fpub` package.

Every step is also a command line command and an MCP tool, so Claude Code and other agents drive it the same way people do. The window has an agent dock, with a shell and a tab for Claude Code, Codex, OpenCode, Grok Build, Cursor, Antigravity and Ollama, that starts them with those tools connected, and an Assistant that runs FormPublisher's own commands through a language model provider you choose.

It also previews the site on device sizes from its own static host, runs static, live and deep checks, builds deterministic, Ed25519-signed packages, and prepares a folder with the exact commands for six hosts (it never uploads). After you deployed the folder yourself, the live-site check reads your public site and says what to fix. It keeps removed items in a Trash you can restore from, lets you rebind keyboard shortcuts, receives sites sent from FormWeb and ships a demo on a sample site, in the app and offline in `demo/index.html`.

## Status at a glance

| Area | State |
| --- | --- |
| Import, routes, preview, static and live checks, packages and signatures, publish folders for six hosts | Stable, released |
| Desktop apps for macOS, Windows and Linux | Released through FormCompiler. The CHANGELOG for v0.13.0 and v0.14.0 says the desktop shell was not tried on macOS, Windows or a Wayland desktop, and the new titlebar on no real Linux or Windows desktop |
| Deep checks | Working where Chrome or Edge is installed; desktop only |
| Agents over MCP, the command line, the agent dock | Stable. The engine's tests use stand-in programs; real installs of the agent programs were not run for v0.13.0 |
| Providers and the Assistant (v0.14.0) | Released; no language model was called with a key in that release's checks |
| Android (Android 14 or later, arm64) | **In testing.** The APK builds in FormCompiler's experimental Android job (fixed in v0.14.1); it has not been run on a device by the maintainers ([[Android]]) |
| Uploading to a host | **Not built, by design.** FormPublisher writes folders and commands; you deploy |

## Where to go

| Page | What it covers |
| --- | --- |
| [[User-Manual]] | The user manual, for people using FormPublisher |
| [[Getting-Started]] | Install, run, the desktop download, the Android APK, the first import |
| [[Architecture]] | The engine, the interface, the shells, the guards |
| [[Templates]] | Start a site from a FormWeb starter, the fixed release, the hash checks |
| [[Importing-Sites]] | The ways in, including `.fweb` projects and `.fpub` packages |
| [[Preview]] | The site host, device sizes, theme, motion and network |
| [[Checks]] | Static, live and deep problems |
| [[Packages-and-Signatures]] | site.zip, publish.json, keys and signing |
| [[Publishing]] | The six hosts, the Publish sheet, receiving from FormWeb |
| [[Hosting]] | The hosting guide, forms, analytics, the live-site check |
| [[Agents-and-MCP]] | The command line, the MCP server, the agent dock, the Assistant, the skills |
| [[Android]] | The Android app: how it is built, what works, what stays on the desktop |
| [[Development-Workflow]] | Conventions, the CI checks, branches and pull requests |
| [[Releasing]] | The version sites, the checks, the release commit, the build in FormCompiler |
| [[Troubleshooting]] | Known failure modes and their fixes |

The whole manual is `docs/MANUAL.md`, the hosting guide is `docs/HOSTING.md`, and the branch model is `.docs/BRANCHING.md`.

## Editing this wiki

The source of truth is `.docs/wiki/` in this repository. Edit pages there on a `docs/*` branch and merge them through a pull request like any other change. The `wiki` workflow (`.github/workflows/wiki.yml`) publishes the folder to the GitHub wiki on every push to main that touches `.docs/wiki/`, and can be run by hand. Direct edits in the GitHub wiki UI are overwritten at the next publish, so keep changes in the repository. The GitHub wiki must have one page created by hand once before the first publish; until then the workflow stops and says so.

Changing a subsystem's contract means updating its page in the same pull request.

Formatting rules for every page: no emoji anywhere, no em dash (use an interpunct `·`, a comma, a colon or parentheses), versions written `v1.2.3` with dots, times in US Eastern.
