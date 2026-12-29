# android HASHOUT_LOG

Living log for FormPublisher's Android shell, _v0.14.0. The Kotlin carries no comments; the reasons live here, anchored by file and symbol. Times are US Eastern.

## Org navi map

```
settings.gradle.kts, build.gradle.kts      one app module; AGP 8.13.2, Kotlin 2.2.21, Chaquopy 17.2.0, Gradle 8.14.3
app/build.gradle.kts                       version from src-tauri/tauri.conf.json or -PformpublisherVersion, arm64-v8a, minSdk 34, signing, chaquopy, staged jniLibs
app/src/main/AndroidManifest.xml           one activity, content-only VIEW and SEND filters for .zip, .fweb and .fpub, EngineProvider, loopback-only cleartext
app/src/main/java/ai/nodemode/formpublisher/   FormpublisherApp, Engine, MainActivity, Files, SecretKey (shared), Termux (shared), EngineProvider (shared)
staged/                                    written by setup/build_android, never committed
```

## 1. FormPDF's shell, FormPublisher's names · _v0.14.0, logged 2026-12-15

kind: feat · contracts C5, C9

The layout, versions and signing are FormPDF's. What differs: the package and application id (`ai.nodemode.formpublisher`, formcompiler's `catalog.identifier`), the Python entry (`formpublisher_android.start(home, nativeLibraryDir, secretKey)`), the file types, and one program in `jniLibs`: `libformweb_core.so`. Android lets an app run a program only from its native library folder, so `extractNativeLibs="true"` and `useLegacyPackaging = true` put it there as a plain file, and the engine starts it from `nativeLibraryDir` through `FORMPUBLISHER_FORMWEB_CORE`. It is never linked into the app.

## 2. The secrets key (FormSecretKey.load)

`SecretKey.kt` is the family's shared file, unchanged but for the package line. Before Python starts, `Engine` calls `FormSecretKey.load(context, "formpublisher-secrets")`, passes the bytes to `formpublisher_android.start` in the process and zeroes them in Kotlin right after; the engine hands them to `secret_store.use_android_key`, which configures `form_secrets` in Android mode, so signing keys and provider keys are sealed in `files/FormPublisher/secrets.sealed` with no key file anywhere. A `SecretKeyError` stops the start and the app shows its message as it is; nothing is made anew over an existing key, and the engine refuses to start at all without the key.

## 3. Files in (MainActivity.take, Files.bringIn)

VIEW and SEND take only `content:` URIs. The file is copied into `files/FormPublisher/shared` under a safe name that keeps `.zip`, `.fweb` or `.fpub` (or gets one from the MIME type; an `application/octet-stream` without one of those endings is refused), stopping at 600 MB, the engine's own body limit. The window is then handed the full path through `window.__formpublisherOpen`, and imports it through `/api/sites/import` with that path, the same route Open Folder and the MCP `import_site` use.

## 4. Files out (MainActivity.download, Files.fetch)

Every download in the window is a link to the engine (`/api/builds/{id}/download`, `/api/builds/{id}/fpub`). A WebView does nothing with a download by itself, so the `DownloadListener` takes links on the engine's own address only, fetches the file from the engine (GET routes need no window key, and the request carries the exact loopback Host the engine wants) into the app's cache, and asks where to keep it with `ACTION_CREATE_DOCUMENT`. The cache copy is deleted once copied or when the person cancels.

## 5. Engine discovery (EngineProvider, C9)

`EngineProvider.kt` is the reviewed shared copy: no custom permission, `<applicationId>.engine`, answers only callers signed with the same key. `Engine` publishes the address and window key once the engine serves, with an empty MCP path (FormPublisher's MCP server is stdio, on a computer), and calls `EngineProvider.clear()` when the start fails and when the engine thread ends.

## 6. Termux (Termux.kt, Bridge)

The shared bridge, unchanged but for the package line. The window reaches it through `FormpublisherAndroid.termuxProbe`, `termuxAllow` and `termuxStart`, each answered through `window.__formpublisherAndroidDone(token, value)`, and only while the WebView shows the engine's own page.

## 7. The Chaquopy runtime's second source (setup/android_wheels.py :: target) · _v0.14.1, logged 2026-12-16

kind: fix · the first formai-build run

The family's Android builds all fetch the same Chaquopy runtime zip at once, and Maven Central answered some of them with 429 Too Many Requests and once with 404, so their wheel step stopped. `target()` now tries Maven Central three times, then Google's mirror of Maven Central, which serves the identical file, and refuses any download whose SHA-256 is not `TARGET_SHA256`, the pin for Chaquopy 3.13.16-0.

## 8. packaging in the build venv (setup/build_android, step 2) · _v0.14.1, logged 2026-12-16

kind: fix · the first formai-build run

The notices step runs `setup/notices_android.py` with the staged venv's Python, and it imports `setup/notices_python.py`, which needs `packaging`; the venv had only maturin, so a clean runner stopped with "No module named 'packaging'". Step 2 now installs `packaging==26.4` beside `maturin==1.16.0`.

## 9. The engine answers its own window only (backend/formpublisher_android.py `OwnWindowOnly`, MainActivity.kt `open`, Files.kt `fetch`) · _v0.15.3, logged 2026-12-29

kind: change · Android only

Every app on a device can reach 127.0.0.1. Whatever is under `/api/`, sockets too, needs the window key. The check wraps the whole app in the start file, so a route added later has it, and the desktop engine is untouched. `/api/receive/formweb` stays open: FormWeb sends a site there without a key, on the desktop too, and the route can only add a site.

Previews, downloads and sockets cannot carry a header. The shell sets the key as a cookie (HttpOnly, SameSite=Strict) before it loads the page, and the check takes it for GET, HEAD and sockets only; a change still needs the header. `Files.fetch` sends the same cookie.

Run: the engine started through `formpublisher_android.start` on Linux, asked with and without the key, and the built window in Chrome with the cookie. No APK was built and no device was tried.
