# FormPublisher for Android

FormPublisher on Android tablets, Samsung DeX, Chromebooks and other large-screen Android devices, and on phones. It is the same window and the same engine as the desktop app: the routes strip, the preview, the checks, the package sheet, the signing keys and the publish sheet are the ones a computer runs.

## How it works

| Part | What it is |
| --- | --- |
| Engine | `backend/` unchanged, run inside the app by Chaquopy (Python 3.13). `backend/formpublisher_android.py` starts it on `127.0.0.1` at a free port, in a thread of the app's own process, with its data in `files/FormPublisher`. |
| formweb-core | The FormWeb engine crates vendored in `vendor/formweb-native`, built for `aarch64-linux-android` by `setup/build_android` and carried as `lib/arm64-v8a/libformweb_core.so`, its own program. The engine starts it from the app's native library folder to open `.fweb` projects, exactly as the desktop engine starts its `formweb-core`. |
| Window | `frontend/dist`, served by the engine and shown in an Android WebView. |
| Window key | The engine hands its key to the app, which gives it only to pages from the engine's own address (a document-start script limited to that origin), as the desktop shell does. |
| Keys | Signing keys and provider keys are kept AES-GCM encrypted in `files/FormPublisher/secrets.sealed` by the family's shared store (`backend/app/services/form_secrets.py`). The data key is made on first start, wrapped by a key in the Android Keystore (the shared `SecretKey.kt`) and handed to the engine in the process, never through an environment variable. If it cannot be unwrapped, the engine does not start and the app says why; nothing is replaced. |
| Shell | `app/src/main/java/ai/nodemode/formpublisher/`: `MainActivity` (the WebView, files in, downloads out, the Termux bridge), `Engine` (starts Python once per process), `Files`, `SecretKey`, and the family's shared `Termux` and `EngineProvider`. |
| Packages | `backend/requirements_android.txt`. cryptography and cffi come from Chaquopy's repository, pydantic-core and rpds-py are built by `setup/android_wheels.py`, the rest are pure Python. |

## What Android adds

- Open a FormWeb site export (`.zip`), project (`.fweb`) or package (`.fpub`) from Files, Drive, a mail attachment or any app, or share it to FormPublisher. Only `content:` addresses are taken, copied into `files/FormPublisher/shared` up to 600 MB, then imported as a new site or revision.
- Download, Save as .fpub and the package sheet's site.zip go through Android's own save sheet, so a build can go to the device, an SD card or any cloud provider the device has.
- The window knows its form factor: before its first script runs, the app sets `window.__FORM_PLATFORM__ = {os: "android", form, keyboard}`, where form is `desktop` (at least 1024 dp wide with a mouse or touchpad), `tablet` (at least 600 dp) or `phone`, and fires `form-platform` when that changes. The whole menu row shows on every form factor, touch-sized on tablets and phones and scrolling sideways when it does not fit.
- The agent dock has the Assistant (the language model provider chosen in Preferences, Providers), Ollama (a server reached by its address) and Termux agents.
- Other Form apps signed with the same key find the engine through `EngineProvider` (authority `ai.nodemode.formpublisher.engine`).

## Agents through Termux

Claude Code, Codex, OpenCode and Grok Build run on the device inside [Termux](https://termux.dev). The Termux agents tab checks that Termux is installed, asks for Termux's Run commands permission, asks Termux which of `claude`, `codex`, `opencode` and `grok` it has and lists only those, and shows the two setup steps when Termux does not answer. Ollama is reached by its address. Cursor and Antigravity have no Android build and never appear.

## What stays on the desktop

Terminal tabs inside FormPublisher, the deep check (it drives a desktop Chrome or Edge), Reveal Site Folder and Open Folder (Android gives an app no folders of other apps) need what Android does not give an app. They say so where they are used, or the window does not offer them there. The formpublisher MCP server runs on a computer.

## Build

```bash
setup/build_android 0.14.0
```

It needs Java 17 or newer, the Android SDK (`ANDROID_SDK_ROOT`), Node 22, Python 3.13 as `python3.13` and Rust with the `aarch64-linux-android` target; it installs NDK 28.2 unless `NDK_HOME` names one. The result is `release-dist/formpublisher-<version>-android-arm64.apk`, signed with the family's release key when `FORMAI_ANDROID_KEYSTORE` (a path), `FORMAI_ANDROID_KEYSTORE_PASSWORD`, `FORMAI_ANDROID_KEY_ALIAS` and `FORMAI_ANDROID_KEY_PASSWORD` are set (`FORMPDF_ANDROID_*` work as fallbacks), and with Android's debug key otherwise.

## Requirements

Android 14 (API 34) or newer on 64-bit Arm (`arm64-v8a`), and an Android System WebView recent enough to run start-of-document scripts.
