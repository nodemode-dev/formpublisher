# Android, providers and menus

What FormPublisher 0.14.0 added for the Form suite sprint, and the rules that hold for it. Read the matching HASHOUT logs before changing any of it.

## Android

- `android/` is FormPDF's Kotlin and Chaquopy shell with FormPublisher's names (`ai.nodemode.formpublisher`), minSdk 34, arm64-v8a. `setup/build_android [version]` writes `release-dist/formpublisher-[version]-android-arm64.apk`.
- `backend/formpublisher_android.py` starts the unchanged engine on a free loopback port in the app's process, with its data in `files/FormPublisher`, and refuses to start without the Keystore-wrapped data key. It sets `FORMPUBLISHER_PLATFORM=android`; `paths.android()` reads it.
- formweb-core is built for `aarch64-linux-android` from `vendor/formweb-native` and shipped as `jniLibs/arm64-v8a/libformweb_core.so`, its own program, started from `nativeLibraryDir` through `FORMPUBLISHER_FORMWEB_CORE`. Never link it into the app.
- `Termux.kt`, `EngineProvider.kt` and `SecretKey.kt` are the family's shared files, unchanged but for the package line. Fixes go to the family first.
- VIEW and SEND take only `content:` URIs, copied with a size cap into `files/FormPublisher/shared`, then imported by path. Downloads from the engine go through Android's save sheet.
- What Android cannot run says so: terminal tabs (`ANDROID_NO_PTY` in `routers/terminal.py`), deep checks (`deep.android_unavailable`). Commands that cannot work there (New Window, Open Folder, Reveal Site Folder, Minimize, Maximize, the Install commands) are removed from the command list on Android, so no menu or palette offers them.
- The window reads `window.__FORM_PLATFORM__` (`frontend/src/ui/android.ts`): the desktop layout on a wide window with a mouse, touch-sized controls on tablets, one column on phones with the routes and inspector over the preview. The whole menu row shows on every form factor and scrolls sideways when narrow.
- The Android dock has three tabs of the app's own: Assistant, Termux agents (only the agents Termux reports, or the two setup steps) and Ollama (reached by its address).

## Providers and the Assistant

- The setting is `providers` and `assistant` in `settings.json` (`settings.section`), in the family's shape: nine presets and the person's own OpenAI-compatible entries, `assistant.enabled` false by default.
- OpenCode's preset is `https://opencode.ai/inference/openai/v1`; `gpt-` models go to `/responses`, models the list marks Anthropic-compatible to `https://opencode.ai/inference/anthropic/v1/messages`, the rest to `/chat/completions`. A stored `https://opencode.ai/zen/v1` keeps working. Anthropic uses Messages; every other preset uses chat completions.
- Keys are `provider:[id]` in the shared store. They are sent only to the chosen address, and only over https or to this device.
- The Assistant tab sends the window's command list to `/api/assistant/ask`; the model answers with `run_command` calls, the window runs them and posts the results to `/api/assistant/answer`. Risky commands, native text-editing commands, window controls and installs are never offered to it.

## Titlebar and menus

- One command list in `frontend/src/ui/chrome.ts` feeds the menu bar, the shortcuts, the command palette, the Assistant and, on macOS, the native menu.
- Linux and Windows: the main window is built undecorated (`titlebar::decorated`), and the boot script marks `has-own-titlebar` before the first paint from `window.__FORMPUBLISHER_TITLEBAR`. The titlebar holds the icon, the menus, the site's name, the tools and minimise, maximise or restore and close; empty space drags, a double-click maximises, and `.fp-edges` resize the window.
- Linux only: Use the Desktop's Titlebar (Preferences, General, and View) is kept in the app config folder and read before the window is built.
- macOS: the boot script marks `has-native-menus` before the first paint and the menus live only in the global menu bar. No menu bar is drawn inside a window on macOS, ever.

## The agent dock

- OpenCode and Ollama are registered with the finder from `agent_programs.py` at import, and Grok's title is Grok Build there; the dock folder and `agent_lookup.py` stay byte copies.
- An OpenCode tab gets `formpublisher_tab` as a local MCP server in `opencode.json` (0600) in its own folder. An Ollama tab runs the model chosen in Preferences, Providers, or the first one Ollama lists.
