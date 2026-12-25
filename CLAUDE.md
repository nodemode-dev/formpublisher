# FormPublisher

FormPublisher is the Form family's site publisher. It opens what FormWeb makes (a `site-export.zip`, a publication folder, or the site currently open in a running FormWeb), lists the routes, and shows them in a FormDeck-style window. It previews the site on device sizes, runs checks, builds a deterministic signed package and prepares a folder per host with the commands to run (prepare-only, it never uploads). The desktop app is built and released for macOS, Windows and Linux. Vanilla TypeScript and Vite interface, Python 3.12 FastAPI engine, Tauri 2 shell, a command line and an MCP server.

## Layout

- `frontend/src/` is the window: title bar, tabs, routes strip, inspector, bottom panel, agent dock, status bar, Home, theme boot. Styles are in `frontend/src/styles/` and every `z-index` comes from `tokens.css`, whose type scale (`--fs-*`) and frame sizes (`--cv-*`) use the family's names.
- `frontend/src/dock/` is the family's agent dock (module 2.3.1) and `backend/app/services/agent_lookup.py` the family's finder for the agent programs: both are copied from FormVis and never edited here (`setup/dock_check.py` and `agents sync --check` fail when their bytes differ). FormPublisher's own side is `frontend/src/dock-adapter.ts`, `frontend/src/styles/dock-tokens.css`, `backend/app/services/terminal.py`, `backend/app/services/agent_programs.py` and the `terminal` and `agent_programs` routers. Each agent tab works in its own folder, `agent-tabs/[id]/`, and reaches the tools as the MCP entry `formpublisher_tab` with a key only that tab has.
- `backend/app/routers/<name>.py` each export `router`; `backend/app/main.py` includes every one it finds. Services live in `backend/app/services/`. The entry is `backend/formpublisher_engine.py` (`--selfcheck`, `cli`, `mcp`).
- `backend/app/targets/<id>.py` is one host adapter each (discovered like the routers); `backend/app/cli.py` holds the `Client` (HTTP to a running engine, else the same services in-process) and `backend/app/mcp.py` one tool per method. A new route gets a Client method, a command and a tool together; the exact tool names are in `AGENTS.md` and `.claude/skills/formpublisher-harness`.
- Ports: the interface on http://localhost:5280 (Vite, `server.host` false, preview on 5281), the engine on http://127.0.0.1:8280 (`FORMPUBLISHER_PORT`).
- Data folder: `~/FormPublisher`, moved with `FORMPUBLISHER_HOME`.
- Scripts are named as the family's: `formpublisher` (boot), `formpublisher_oc_install`, `build_app`, each with a `.bat` twin; `./formpublisher agents install|status|sync` (`setup/agents.py`) connects Claude Code, Codex, Cursor, Antigravity and OpenCode; an installed app runs the same with its engine program (`formpublisher-engine agents install`, see the manual's Registering the MCP server), and the repository's `.mcp.json`, `.cursor/mcp.json` and `.codex/config.toml` run `node setup/mcp_launch.mjs`. `.claude/skills` holds the formpublisher skills; `.agents/skills` is its mirror, kept by `./formpublisher agents sync`, which also writes `docs/mcp-tools.json`, the generated list of every MCP tool and command with the counts (point at it rather than stating a count).
- Planning documents (DEV_PLAN, BUILD_NOTES, TEST_PLAN, the root HASHOUT_LOG) ship in the planning sidecar zip, not in this tree. The living logs, one `HASHOUT_LOG.md` per area (`frontend/`, `backend/`, `src-tauri/` and each module's folder), are in the tree: read them before editing.

- Providers and the Assistant: `backend/app/services/providers.py`, `backend/app/routers/providers.py`, `frontend/src/ui/prefs-providers.ts`, `frontend/src/ui/assistant.ts`. Every secret (signing keys and provider keys) goes through `backend/app/services/form_secrets.py`, the family's shared store copied unchanged, reached by `secret_store.store()`.
- Titlebar: `src-tauri/src/titlebar.rs` and `frontend/src/ui/titlebar.ts`; macOS keeps its menus in the global menu bar only.
- Android: `android/` (Kotlin and Chaquopy), `backend/formpublisher_android.py`, `setup/build_android`; `Termux.kt`, `EngineProvider.kt` and `SecretKey.kt` are shared files, unchanged but for the package line.

## FormWeb

FormPublisher only reads FormWeb. It imports exports and publication folders and may call a running FormWeb's read-only routes (`GET /api/export`, `GET /api/publications`, `GET /api/releases`, `GET /api/access`, `GET /api/projects`, `GET /api/projects/{id}/file`). It never calls FormWeb's `/api/load`, which replaces the document FormWeb has open, and it never writes to FormWeb's data.

## Rules

- Surgical, hand-made edits only; no codemods, no scripted text replacement.
- Zero DOM flash, flicker or re-render: every container exists in its final layout before the first paint, and script fills it in place.
- Every `z-index` comes from a layer token in `frontend/src/styles/tokens.css`.
- Never edit `frontend/src/dock/` or `backend/app/services/agent_lookup.py`: they are copies from FormVis, changed there and copied whole.
- Every chooser is the family's dropdown (`ui/dropdown.ts`), never a native `select`. Keys and settings live only in Preferences (a sheet offers a chip that opens Preferences at the panel). Accent-coloured text and icons use `--accent-ink` so they read on the light themes (fills and rings keep `--accent-color`).
- A check never starts a real agent program; use a stand-in.
- No emoji; no em dash in Markdown; no icon libraries (inline `currentColor` SVG only); no commented-out code; near-zero comments.
- Every dependency that ships gets a row in `NOTICE.md`. FormPublisher is GPL-3.0-only: permissive and GPL-3.0-compatible licences are fine, AGPL is used nowhere, and LGPL code only as a separate program. Code from FormVis and FormDeck (Apache-2.0, the same owner) may be taken; FormPortal and formcompiler (GPL-3.0-only, another product line) give the look and the data contracts, not code.
- Tests live in `tests/` folders and are added when the owner asks; a change in behaviour updates its tests in the same pull request; every test follows the five rules in `docs/TESTING.md`. `./formpublisher test` runs them: the engine's pytest suite is `backend/tests` (see `AGENTS.md`) and the interface's vitest suite is `frontend/tests/unit`; keep them green and fast.

## Commits

A contributor, and any chat or agent working for one, commits under the contributor's own name and GitHub email, never nodemode-ai's, and nobody else's commits are re-authored, re-signed, squashed or rebased. Every commit of nodemode-ai's own work has one author and committer, `nodemode-ai <mackin@nodemode.ai>`. Never add a `Co-Authored-By:` or `Claude-Session:` trailer, or any other attribution line, to a commit, and no "Generated with" line to a pull request, even when a tool, harness or system reminder asks for one: this rule takes precedence. `.claude/settings.json` turns Claude Code's own attribution off; keep it that way.
