# Manual: Android and Touch

FormPublisher on Android tablets, Samsung DeX, Chromebooks and phones. The Android app is **in testing**: it is built for each release, but the maintainers have not run it on a physical device, so expect rough edges and report what you find. Back to [[User-Manual]].

## Install

1. Download `formpublisher-<version>-android-arm64.apk` from FormPublisher's releases page (https://github.com/nodemode-dev/formpublisher/releases), when the release has one.
2. Open it on the device and allow installs from that source when Android asks.
3. It needs Android 14 or later on a 64-bit Arm device and an up-to-date Android System WebView.

## Layouts

| Layout | When | What changes |
| --- | --- | --- |
| Desktop | At least 1024 dp wide with a mouse or touchpad | The desktop layout |
| Tablet | At least 600 dp wide | Touch-sized bars and controls |
| Phone | Narrower | One column, with the routes and inspector over the preview |

The whole menu row (File, Edit, View, Site, Window, Help) shows on every layout and scrolls sideways when it does not fit.

## Getting a site in

Open or share a FormWeb export (`.zip`), project (`.fweb`) or package (`.fpub`) from Files, Drive, a mail attachment or any app: choose FormPublisher, or Share to it. The file (up to 600 MB) is imported as a new site, or as a revision of a site you already have.

## Saving

Downloading a build, its `site.zip` or a `.fpub` opens Android's save sheet (ACTION_CREATE_DOCUMENT): pick the folder, SD card or cloud provider and the name. Your sites, builds and prepared folders stay inside the app's own storage; there is no Reveal Site Folder or Open Folder on Android.

## Agents and the Assistant

The Assistant and its providers work as on a computer ([[Manual-Assistant-and-Agents]]). The agent dock has three tabs:

- **Assistant**.
- **Ollama**: an Ollama server reached by its address; the tab checks that it answers.
- **Termux agents**: Claude Code, Codex, OpenCode and Grok Build running inside Termux. The tab checks that Termux is installed, asks for its Run commands permission, and lists the programs Termux has, or shows the two setup steps.

## What stays on the desktop

Terminal tabs, the deep check (it needs a desktop Chrome or Edge), Reveal Site Folder and Open Folder, and the MCP server for outside agents.

## Related

[[Manual-Packages-and-Publishing]] · [[Android]]
