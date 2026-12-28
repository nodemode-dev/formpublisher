# Development Workflow

How changes to FormPublisher are made, checked and merged. The branch model and tags are in `.docs/BRANCHING.md`; releases are on [[Releasing]].

## Conventions

- **Read first.** `CLAUDE.md`, then the HASHOUT log of the area you touch: `frontend/HASHOUT_LOG.md`, `backend/HASHOUT_LOG.md`, `src-tauri/HASHOUT_LOG.md`, `android/HASHOUT_LOG.md`, `vendor/formweb-native/HASHOUT_LOG.md`.
- **No comments in code.** Near-zero comments and no commented-out code; the reasons go in the area's HASHOUT log, with the version and a date in US Eastern time.
- **Surgical edits.** Hand-made, one region at a time; no codemods, no scripted text replacement.
- **No flashes.** Every container exists in its final layout before the first paint, and script fills it in place. Every `z-index` comes from a layer token in `frontend/src/styles/tokens.css`.
- **Shared copies.** Never edit `frontend/src/dock/` or `backend/app/services/agent_lookup.py`: they are copies from FormVis, checked by `setup/dock_check.py` and `./formpublisher agents sync --check`.
- **Choosers and settings.** Every chooser is the family's dropdown (`frontend/src/ui/dropdown.ts`). Keys and settings live only in Preferences.
- **No emoji, no em dash in markdown, no icon libraries.**
- **Versions with dots.** `v0.14.1` in tags and prose; the 18 version sites are on [[Releasing]].
- **Commits.** Conventional Commits with the version in the summary, no trailers. nodemode-ai's own work is committed as `nodemode-ai <mackin@nodemode.ai>`; a contributor, and any chat or agent working for one, commits under the contributor's own name and GitHub email, and nobody else's commits are re-authored, re-signed, squashed or rebased. The last commit of a release is `chore(release): X.Y.Z`.
- **Tests.** Tests live in tests folders (`backend/tests/`, and the interface tests run with vitest) and are added when the owner asks; a change in behaviour updates its tests in the same pull request, following `docs/TESTING.md`. A check never starts a real agent program; use a stand-in. `./formpublisher test` runs them.
- **Licences.** Every dependency that ships gets a row in `NOTICE.md`; FormPublisher is GPL-3.0-only.

## Pull requests

Branch from main (`feat/<topic>`, `fix/<topic>`, `docs/<topic>`, `chore/<topic>`), keep the branch short-lived, and open a pull request into main. Pull requests merge with a merge commit through the owner's `fpush`, never squashed. Desktop and Android builds belong to FormCompiler.

## What CI checks

`.github/workflows/ci.yml` runs on pushes to main, on every pull request, and by hand.

| Job | What it runs |
| --- | --- |
| `frontend` | `npm ci`, `npm audit --audit-level=low`, `npm run build`, `npm run typecheck:dock` |
| `engine` | `python setup/lock_requirements.py --check`, the hashed install of `backend/requirements.lock`, the pinned Rust toolchain, `python setup/i18n_check.py`, `python setup/dock_check.py`, `python backend/formpublisher_engine.py --selfcheck`, a byte-compile, `./formpublisher agents sync --check`, `./formpublisher vendor --check`, the `formweb-core` build and self check, and `bash -n` on the shell scripts |
| `windows-shell` | `build_app.bat --check-tools`, the pinned Rust version, `cargo check --locked` in `src-tauri/` |
| `macos-shell` | `cargo check --locked` in `src-tauri/` and the shell syntax of `build_app` and `setup/freeze_backend` |
| `tests` | `python setup/notices.py --check`, the `formweb-core` build, `python -m pytest -q backend/tests`, and the interface tests (`npx vitest run` in `frontend/`) |

`.github/workflows/wiki.yml` publishes `.docs/wiki` to the GitHub wiki after a merge to main.

## Local checks before a pull request

```bash
./formpublisher doctor
./formpublisher agents sync --check
./formpublisher vendor --check
python setup/i18n_check.py
python setup/lock_requirements.py --check
python -m pytest -q backend/tests
cd frontend && npm run build
```

## Related

[[Releasing]] · [[Troubleshooting]] · `.docs/BRANCHING.md`
