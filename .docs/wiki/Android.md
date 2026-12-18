# Android

FormPublisher for Android (since v0.14.0) is the same window and engine as the desktop app, inside one Android app. Chaquopy runs the engine (`backend/`, unchanged) in a thread of the app's own process on 127.0.0.1 at a free port. `formweb-core`, built from the vendored FormWeb crates for `aarch64-linux-android`, is carried as its own program to open `.fweb` projects. An Android WebView shows the window. It targets Android 14 (API 34) or later on 64-bit Arm. It is **in testing**: the CHANGELOG for v0.14.0 says the app was not built or run on a device in that release's checks, v0.14.1 fixed the build in FormCompiler, and no maintainer has run it on a physical device.

## Layout

| Path | What lives there |
| --- | --- |
| `android/settings.gradle.kts`, `android/build.gradle.kts`, `android/app/build.gradle.kts` | One app module, minSdk 34, arm64-v8a, signing, Chaquopy |
| `android/app/src/main/AndroidManifest.xml` | One activity, VIEW and SEND filters for `.zip`, `.fweb` and `.fpub` (content addresses only), `EngineProvider` |
| `android/app/src/main/java/ai/nodemode/formpublisher/MainActivity.kt` | The WebView, files in, downloads out through ACTION_CREATE_DOCUMENT, the form factor, the Termux bridge |
| `android/app/src/main/java/ai/nodemode/formpublisher/Engine.kt` | Starts Python once per process |
| `android/app/src/main/java/ai/nodemode/formpublisher/Files.kt` | Copying shared files in, up to 600 MB |
| `android/app/src/main/java/ai/nodemode/formpublisher/SecretKey.kt` | The family's shared Keystore-wrapped data key |
| `android/app/src/main/java/ai/nodemode/formpublisher/Termux.kt`, `android/app/src/main/java/ai/nodemode/formpublisher/EngineProvider.kt` | The family's shared Termux bridge and engine provider (authority `ai.nodemode.formpublisher.engine`) |
| `backend/formpublisher_android.py` | Starts the engine with its data in the app's storage |
| `backend/requirements_android.txt` | The engine's Android packages |
| `setup/build_android` | Builds the APK |
| `setup/android_wheels.py` | Builds pydantic-core and rpds-py for Android; fetches the Chaquopy runtime from Maven Central or Google's mirror and checks its pinned SHA-256 (v0.14.1) |
| `setup/notices_android.py` | Third-party notices for what the APK carries |
| `frontend/src/ui/android.ts`, `frontend/src/ui/dock-termux.ts`, `frontend/src/ui/dock-ollama.ts` | The window's Android side |
| `android/README.md`, `android/HASHOUT_LOG.md` | How the shell works and why |

## How the APK is built

`setup/build_android [VERSION]` (VERSION defaults to `src-tauri/tauri.conf.json`) needs Java 17, the Android SDK (`ANDROID_SDK_ROOT` or `ANDROID_HOME`), Node 22, Python 3.13 as `python3.13` and Rust with the `aarch64-linux-android` target; it installs NDK 28.2 unless `NDK_HOME` names one. It builds the window, `formweb-core` for Android (carried as libformweb_core.so in the APK's arm64-v8a library folder), the Android wheels, and runs Gradle. The result is `release-dist/formpublisher-<version>-android-arm64.apk`, signed with the family's release key when `FORMAI_ANDROID_KEYSTORE`, `FORMAI_ANDROID_KEYSTORE_PASSWORD`, `FORMAI_ANDROID_KEY_ALIAS` and `FORMAI_ANDROID_KEY_PASSWORD` are set (`FORMPDF_ANDROID_*` work as fallbacks), and with Android's debug key otherwise.

In a release, FormCompiler's entry for FormPublisher has an `android` extra marked experimental that runs `setup/build_android "$FORMCOMPILER_VERSION"` and attaches the APK. A failed experimental extra does not block the desktop release.

## What works and what does not

| Works (by the code) | Stays on the desktop |
| --- | --- |
| Home, routes, preview, static and live checks | Terminal tabs |
| Packages, signing keys, `.fpub`, the Publish sheet | The deep check (it drives a desktop Chrome or Edge) |
| Importing `.zip`, `.fweb` and `.fpub` from Files, Drive, mail or Share | Reveal Site Folder and Open Folder |
| Downloads through ACTION_CREATE_DOCUMENT | The stdio MCP server |
| Providers and the Assistant, Ollama by its address | Cursor and Antigravity (no Android build) |
| Claude Code, Codex, OpenCode and Grok Build inside Termux | |

**Saving.** Every download in the window is a link to the engine (a build's site.zip, its `.fpub`). A WebView does nothing with a download by itself, so the activity's download listener takes links on the engine's own address only, fetches the file into the app's cache, and asks where to keep it with ACTION_CREATE_DOCUMENT; the person picks the device, an SD card or a cloud provider. The cache copy is deleted once copied or when the person cancels.

**Keys.** Signing keys and provider keys are AES-GCM encrypted by the family's shared store (`backend/app/services/form_secrets.py`). The data key is made on first start, wrapped by a key in the Android Keystore and handed to the engine in process, never through an environment variable. If it cannot be unwrapped, the engine does not start and the app says why.

**Form factor.** The app sets `window.__FORM_PLATFORM__` to `{os: "android", form, keyboard}` before the first script runs: `desktop` (at least 1024 dp with a mouse or touchpad), `tablet` (at least 600 dp) or `phone`. Phones get one column with the routes and inspector over the preview. The whole menu row shows on every form factor and scrolls sideways when it does not fit.

## The contract

1. Intents take `content:` addresses only, with a size cap.
2. Every file that leaves the app goes through ACTION_CREATE_DOCUMENT.
3. Desktop-only commands are not offered on Android, or say why where they are used.
4. The engine never starts without the unwrapped data key.

## Related

[[Architecture]] · [[Manual-Android-and-Touch]] · [[Releasing]]
