<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/app-icon/formpublisher-256.png">
    <img src="assets/app-icon/formpublisher-light-256.png" width="128" height="128" alt="FormPublisher icon: three puzzle pieces, one lifted in violet and coral, on a rounded square">
  </picture>
</p>

<h1 align="center">FormPublisher</h1>

<p align="center">
  <b>FormPublisher - instead of Wix & Squarespace: the do-it-yourself version of a site builder, with no monthly subscription.</b><br>
  Start from a template, edit it in FormWeb, then check, package and sign it here.<br>
  Host it yourself with the guide, paying only your own host and domain.<br>
  Runs locally, no account. Free & open-source under GPL-3.0.
</p>

<p align="center">
  What it does not do: FormPublisher hosts nothing, uploads nothing and buys no domain, and it has no editor of its own. Sites are edited in FormWeb, free and in the same family, and FormWeb, not FormPublisher, has the CMS. The sites FormPublisher prepares are static files, so on your host neither app gives them a shop checkout, bookings, member accounts, email campaigns or a cookie banner. Forms send through your host's form feature or a form service, and the guide shows both. FormWeb's shop, member and consent controls need its own server or a provider you connect.
</p>

<p align="center">
  <img alt="version 0.15.3" src="https://img.shields.io/badge/version-0.15.3-4f6bff?style=flat-square">
  <img alt="Python FastAPI engine" src="https://img.shields.io/badge/Python-FastAPI%20engine-3776ab?style=flat-square&logo=python&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-interface-3178c6?style=flat-square">
  <img alt="Tauri 2" src="https://img.shields.io/badge/Tauri-2-24C8DB?style=flat-square">
  <img alt="License: GPL-3.0" src="https://img.shields.io/badge/license-GPL--3.0-3a3a3a?style=flat-square">
  <img alt="Status: Live - v0.15.3" src="https://img.shields.io/badge/status-Live%20--%20v0.15.3-2ea043?style=flat-square">
</p>

<p align="center">
  <a href="docs/MANUAL.md">Manual</a> ·
  <a href="docs/HOSTING.md">Host it yourself</a> ·
  <a href=".docs/wiki/Home.md">Wiki</a> ·
  <a href="AGENTS.md">Agents</a> ·
  <a href="#run-it-from-source">Run it from source</a>
</p>

<br>

<p align="center">
  <a href="#features">Features</a> · <a href="#everything-in-the-box">In the box</a> · <a href="#built-for-agents">Agents</a> · <a href="#under-the-hood">Under the hood</a> · <a href="#run-it-from-source">Run from source</a>
</p>

<br>

<table>
  <tr>
    <td width="25%" valign="top"><h3>Reads FormWeb</h3>Opens a <code>site-export.zip</code>, a publication folder, or the site currently open in a running FormWeb, and never changes it.</td>
    <td width="25%" valign="top"><h3>Every route</h3>Lists the site's routes from its <code>routes.json</code>: path, page, locale, item and stylesheet.</td>
    <td width="25%" valign="top"><h3>FormDeck's window</h3>Home, tabs, a routes strip, an inspector and a status bar, in the Form family's look, with 26 interface languages.</td>
    <td width="25%" valign="top"><h3>Agent-ready</h3>The window, a command line and an MCP server share one engine, so Claude Code, Codex, Cursor, Antigravity and Grok import and list sites the way a person does. The window's agent dock runs all five with those tools connected.</td>
  </tr>
</table>

<br>

## Features

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Start from a template</h3>
      Templates lists FormWeb's whole-site templates from the public formai-templates repository, read only when you press Get the templates. Start a site from this downloads that one file, keeps it only when its SHA-256 matches, and writes a FormWeb project into a folder you choose. Then Edit in FormWeb, or Publish it here.
    </td>
    <td width="50%" valign="top">
      <h3>Host it yourself</h3>
      The guide (<a href="docs/HOSTING.md">docs/HOSTING.md</a>, and in the window from each prepared host) takes the folder FormPublisher wrote to Netlify, Cloudflare Pages, Vercel, GitHub Pages, nginx or any static host: the steps, your domain's DNS records, HTTPS and updates. You pay your host and your domain, nothing else.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Import a FormWeb export</h3>
      Drop a <code>site-export.zip</code> from FormWeb on Home, or pick it from the file dialog. FormPublisher unpacks it into its own data folder.
    </td>
    <td width="50%" valign="top">
      <h3>Open a publication folder</h3>
      Point it at a FormWeb publication folder (<code>publications/[slug]/[version]/</code>) and it imports the site exactly as FormWeb wrote it.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>The site open in FormWeb</h3>
      With FormWeb running on the same computer, import the site it has open through FormWeb's read-only <code>/api/export</code>. To import another saved project, open it in FormWeb first. FormPublisher only reads; it never replaces or edits what FormWeb has open.
    </td>
    <td width="50%" valign="top">
      <h3>Routes at a glance</h3>
      Every route of the site in a strip beside the stage, with its page, locale, item and stylesheet in the inspector, and the count in the status bar.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>A window you know</h3>
      Home with Start, Recent sites, Builds, Trash and a list of demos (under the title bar, with Recent keeping still when a site arrives), a menubar with File, Edit, View, Site, Window and Help, its shortcuts drawn as key caps (Home is the first item of File; on macOS the menus are in the system menu bar unless View > Menus in Window is on), a Preferences window with its categories on a rail (General, Interface, FormWeb, Checks, Signing keys and About), one tab per open site, a title bar, a status bar, a routes strip, an inspector and a bottom panel that resize by dragging or by keyboard and remember their size (the strip folds to a rail of thumbnails), the family's dropdown for every chooser, list rows drawn as cards with an accent glow, and dark and light themes with a green accent that stays readable on the light ones, built on the same layout as FormDeck.
    </td>
    <td width="50%" valign="top">
      <h3>26 interface languages</h3>
      The interface comes in 26 languages, from English and Spanish to Japanese and Korean, chosen in Preferences.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Preview</h3>
      The mounted site is served by a static host on its own origin (port 8281), as a real host would. Pick a device size, force the dark or light theme, emulate reduced motion, throttle the network to Fast or Slow, and open the current route in your browser. Previewing a site and running the deep check load whatever the site itself references on other hosts (fonts, scripts, images, embeds), so your computer requests those addresses; FormPublisher sends nothing of its own, and the deep check only reports them.
    </td>
    <td width="50%" valign="top">
      <h3>Checks</h3>
      Static checks run offline on the files: links, assets, redirects, sitemap, robots, metadata, images, headings, external requests, forms that post to a local address, size budgets, canonical links, Open Graph tags, structured data, reciprocal hreflang, a favicon, a 404 page, link names and form labels. Live checks report the console, failed requests and layout shift from the preview. A deep check drives the Chrome or Edge you already have (or the browser you name in Preferences, under Checks), in the desktop app too, at two widths on a slow network and CPU, and also measures the largest contentful paint and text contrast: the Problems tab then shows a Speed block with LCP and CLS for each route and width, lab values from your computer (INP needs a real visitor and is not measured). Contrast over images, gradients or moving content is not measured. Prepare warns past Cloudflare Pages' limits of 100 header rules and 2,000 characters a line. Each rule names its source in the manual's <a href="docs/MANUAL.md#where-the-rules-come-from">Where the rules come from</a>.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Package and sign</h3>
      Build a deterministic <code>site.zip</code> with a <code>publish.json</code> that lists every file by SHA-256, reproduce it byte for byte, and sign it with an Ed25519 key. The key's private half is kept in your system's password store (the Keychain on macOS, the Credential Manager on Windows, the Secret Service on Linux), never in a loose file where a store exists, and a key can be exported to an encrypted file and imported on another computer. Keys are managed in Preferences, under Signing keys; the Package sheet only chooses one. Verify tells you whether a package was signed by one of your own keys and warns when the key is not yours. Inspect a build and compare two.
    </td>
    <td width="50%" valign="top">
      <h3>Open .fweb projects</h3>
      Import a <code>.fweb</code> project directly, including FormWeb's version 2 zip projects of up to 512 MiB. <code>formweb-core</code>, built from the vendored FormWeb crates by <code>./setup/install_compiler</code>, exports it to a site the same way FormWeb does.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Publish</h3>
      Prepare a folder for Static zip, Netlify, Cloudflare Pages, Vercel, GitHub Pages or nginx, with the redirects, headers and 404 rule that host expects and the exact commands to run. Each folder is written from the build's own <code>site.zip</code>, can be verified against <code>publish.json</code>, and nothing is ever uploaded.
    </td>
    <td width="50%" valign="top">
      <h3>Receive from FormWeb</h3>
      FormWeb's Send to FormPublisher posts a site to <code>/api/receive/formweb</code> on this computer, or leaves it in the <code>inbox/</code> folder when FormPublisher is closed. The window shows a toast and the site appears in Recent.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Demo</h3>
      Home's Demos row opens four bundled sites: "Lowlight", "Looking Back" and "Harbour Ferries", the three demo sites FormWeb ships, here as its exports, and "Northwind Notes", a sample with problems for the checks to find. A short tour walks Preview, Checks, Package and Publish. <a href="demo/index.html">demo/index.html</a> is the same walk-through offline: open it straight from disk, no network and no build.
    </td>
    <td width="50%" valign="top">
      <h3>Agent tools</h3>
      28 command line commands and 30 MCP tools (listed in <a href="docs/mcp-tools.json">docs/mcp-tools.json</a>, generated from the code) cover the whole path from a template or an import to a prepared folder and its verify, the live-site check after the person deployed it, and the trash, so Claude Code, Codex, Cursor and Antigravity do what a person does in the window. Deleting for good stays a person's action.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Trash</h3>
      Removed sites, builds, keys and prepared folders wait in a Trash on Home with their kind, time and size. Restore puts one back where it came from when the place is free, entries from before 0.1.4 included; one Restore from the trash dialog asks for a place, a passphrase or both when they are needed, and a missing-build or missing-site notice offers Restore. Delete for good and Empty Trash ask first.
    </td>
    <td width="50%" valign="top">
      <h3>Rebindable shortcuts</h3>
      Change any command's keys in the Keyboard Shortcuts dialog. A combination another command holds offers Replace or Cancel, risky ones are refused with a reason, and Reset and Reset all restore the defaults.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Model files left out</h3>
      FormWeb's <code>site.formweb.json</code> and <code>asset-access.json</code> stay out of the prepared host folders unless you tick Keep FormWeb's model files (<code>--include-model</code>, <code>includeModel</code>). The package is unchanged, and each prepared folder says what was left out.
    </td>
    <td width="50%" valign="top">
      <h3>Check and build on arrival</h3>
      Two switches in Preferences, off by default, run the static checks and then a build on every site FormWeb sends, so the problems and the package are ready when you open it. FormWeb also leaves the site's name and project beside the file in the inbox.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Revisions and diffs</h3>
      A site that arrives again gains a revision. Home's site card and the site's panel list the revisions and show the files and routes added, removed and changed between any two. <code>revisions</code> and <code>diff</code> do the same for agents.
    </td>
    <td width="50%" valign="top">
      <h3>Desktop app</h3>
      <code>./build_app</code> freezes the engine into a folder and builds a Tauri 2 shell around it: a splash, one window with no white flash, a single instance, and the engine stopped with the app, even when the app is killed. It prefers port 8280, where FormWeb looks first. When the engine does not start, a dialog says why, with the engine's last lines and the path of its log. Help > Documentation opens the manual inside the window, with the network off too.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Save and open .fpub</h3>
      Save a build as one <code>.fpub</code> file (its <code>publish.json</code>, <code>site.zip</code> and signature) with Save as .fpub in the builds library, <code>fpub BUILD</code> or the <code>save_fpub</code> tool. Open it in another FormPublisher like a zip: the build comes back with its id, and the checksum and the signature are checked first. The same build always saves to the same bytes.
    </td>
    <td width="50%" valign="top">
      <h3>Kept verify results</h3>
      The last Verify result of each prepared host, with its time, is kept beside the prepared folder and shown again in the Publish sheet after a reload or a restart, until that host is prepared again or removed.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Agent dock</h3>
      View, Agent Dock (Cmd or Ctrl+J, or the title bar button) opens the family's shared dock at the bottom of the window, or on its right from a window 960 px wide: a shell, and a tab for Claude Code, Codex, Cursor (<code>cursor-agent</code>), Antigravity (<code>agy</code>) and Grok (<code>grok</code>) for each one found on this computer, even when the app was started from the Finder, the Dock or Explorer. The ask line under the tabs hands a request to Claude Code. Each agent tab works in its own folder in the data folder and reaches FormPublisher's tools through an MCP entry named <code>formpublisher_tab</code>, with a key only that tab has, which ends with the tab; a plain shell gets none. A program that is missing gets an Install button that runs its maker's installer in a tab, the command in view, and opens the program when it is done.
    </td>
    <td width="50%" valign="top">
      <h3>Preferences and keys</h3>
      Preferences has panels for General, Interface, FormWeb, Checks (the browser the deep check drives; empty means Chrome, then Edge, then the usual places), Signing keys (each key and where its secret is kept, New key, Import, Export and Remove) and About. Keys and settings live only there: the Package sheet chooses a key, and its Manage keys chip, the deep check's unavailable row and the FormWeb notice open Preferences at the right panel.
    </td>
  </tr>
</table>

> [!NOTE]
> This version imports, previews, checks, packages, signs and prepares a folder per host; it does not upload anywhere. The desktop app is built from this folder with `./build_app`.

## Language model providers and the Assistant

Preferences, Providers holds the language model providers: OpenCode (`https://opencode.ai/inference/openai/v1`, with `gpt-` models on `/responses`, Anthropic-compatible models on `/inference/anthropic/v1/messages` and the rest on chat completions; a stored `https://opencode.ai/zen/v1` keeps working), OpenCode Go, Anthropic, OpenAI, xAI, Google, OpenRouter, Ollama, LM Studio and your own OpenAI-compatible addresses, each with its model (typed, or picked from List Models) and its key. Keys go to the system keychain, or, where there is none, to an AES-GCM encrypted file readable only by you whose key lives in your config folder; they never go into a settings file and are sent only to the provider you chose. The Assistant, a tab of the agent dock, is off until you turn it on there: you ask in words and it runs FormPublisher's own commands, the ones in the menus, through the provider's tool calls.

## Titlebar and menus

On Linux and Windows FormPublisher draws its own titlebar: the icon, the menus, the site's name, minimise, maximise or restore and close, with drag, double-click and resize edges. On Linux, Preferences, General and View, Use the Desktop's Titlebar hand the titlebar back to your desktop, with the menus in a row of their own under it. On macOS the menus live only in the menu bar at the top of the screen.

## Android

FormPublisher for Android runs on Android 14 and newer (64-bit Arm): the same window and the same engine as the desktop app, inside the app, with formweb-core carried as its own program. It lays out for a desktop-class window with a mouse, a tablet (touch-sized) or a phone (one column), with the whole menu row on every form factor. Open or share a `.zip`, `.fweb` or `.fpub` to it to import a site, and downloads go through Android's save sheet. The agent dock there has the Assistant, Ollama (by its address) and Termux agents: Claude Code, Codex, OpenCode and Grok Build run inside [Termux](https://termux.dev), and the tab lists the ones Termux has or shows the two setup steps. Terminal tabs, deep checks, Open Folder and the stdio MCP server stay on the desktop. `setup/build_android` builds `release-dist/formpublisher-<version>-android-arm64.apk`; `android/README.md` has the details.

## Screenshots

Taken from the running app on the demo site, at 1600 by 1000, in the dark and the light theme.

<table>
  <tr>
    <td width="50%" valign="top"><b>Home</b><br><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/home-dark.webp"><img alt="Home with the Northwind Notes site in Recent and the four demo cards" src="docs/images/home-light.webp"></picture></td>
    <td width="50%" valign="top"><b>Preview</b><br><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/preview-dark.webp"><img alt="The sample site in the preview stage with the routes strip and the inspector" src="docs/images/preview-light.webp"></picture></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><b>Checks</b><br><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/checks-dark.webp"><img alt="The Problems panel listing a broken link, the missing favicon and two heading warnings" src="docs/images/checks-light.webp"></picture></td>
    <td width="50%" valign="top"><b>Package</b><br><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/package-dark.webp"><img alt="The Package sheet with a built, signed and verified package" src="docs/images/package-light.webp"></picture></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><b>Publish</b><br><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/publish-dark.webp"><img alt="The Publish sheet with all six hosts ticked and prepared" src="docs/images/publish-light.webp"></picture></td>
    <td width="50%" valign="top"><b>Prepared folders</b><br><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/publish-results-dark.webp"><img alt="Prepared folders for Static zip and Netlify with their commands" src="docs/images/publish-results-light.webp"></picture></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><b>Publish, model files</b><br><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/publish-model-dark.webp"><img alt="The Publish sheet with the Keep FormWeb's model files check box under the six hosts" src="docs/images/publish-model-light.webp"></picture></td>
    <td width="50%" valign="top"><b>Revisions</b><br><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/revisions-dark.webp"><img alt="The Revisions dialog listing two revisions and the seven files changed between them" src="docs/images/revisions-light.webp"></picture></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><b>Trash</b><br><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/trash-dark.webp"><img alt="Home's Trash page listing a removed site, key and build with Restore and Delete for good" src="docs/images/trash-light.webp"></picture></td>
    <td width="50%" valign="top"><b>Keyboard shortcuts</b><br><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/shortcuts-dark.webp"><img alt="The Keyboard Shortcuts dialog with a key conflict offering Replace or Cancel" src="docs/images/shortcuts-light.webp"></picture></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><b>Preferences</b><br><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/preferences-dark.webp"><img alt="Preferences, FormWeb section, with the Check a site when it arrives and Build a site when it arrives switches" src="docs/images/preferences-light.webp"></picture></td>
    <td width="50%" valign="top"><b>Desktop splash</b><br><img alt="The 360 by 200 splash of the desktop app with the gradient progress bar" src="docs/images/splash.webp"></td>
  </tr>
  <tr>
    <td width="50%" valign="top"><b>Recent, new site arrived</b><br><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/recent-notice-dark.webp"><img alt="Recent sites with the notice row saying 1 new site arrived and the Show button" src="docs/images/recent-notice-light.webp"></picture></td>
  </tr>
</table>

## Everything in the box

<table>
  <tr>
    <td width="33%" valign="top"><h4>In the window</h4>Home · Start and Recent · Builds · Trash · Demos · menubar · site tabs · routes strip · inspector · bottom panel · agent dock · status bar · Preferences · Keyboard Shortcuts</td>
    <td width="33%" valign="top"><h4>Command line and MCP tools</h4>status · sites · import · routes · preview · check · build · inspect · compare · reproduce · sign · verify · keys · fpub · targets · prepare · prepared · verify-prepared · live-check · trash · receive-status · templates · start</td>
    <td width="33%" valign="top"><h4>Ways in</h4>site-export.zip · .fweb project · .fpub package · publication folder · the site open in a running FormWeb · sent from FormWeb (endpoint or inbox) · the demo</td>
  </tr>
  <tr>
    <td width="33%" valign="top"><h4>Templates</h4>The Templates sheet starts a site from eight FormWeb starters · site types (business, portfolio, blog, event, shop) with a filter · read from formai-templates at a fixed release · every file and preview checked against its SHA-256 · a .fweb project in a folder you choose</td>
    <td width="33%" valign="top"><h4>Hosting guide</h4><a href="docs/HOSTING.md">docs/HOSTING.md</a> · a part for each of the six hosts · Updating the site later · Forms · Analytics and search engines · the live-site check in Publish, which reads your public site after you deployed it</td>
    <td width="33%" valign="top"><h4>For agents</h4>28 command line commands and 30 MCP tools, listed in <a href="docs/mcp-tools.json">docs/mcp-tools.json</a> · the agent dock · skills for Claude Code, Codex and Cursor</td>
  </tr>
</table>

## Built for agents

The window, the command line and the MCP server call one engine, so an agent and a person see the same sites, and an import an agent makes appears in the open window at once.

```sh
./formpublisher run status                     # the engine, the data folder, whether FormWeb is reachable
./formpublisher run sites                      # the sites already imported
./formpublisher run import site-export.zip     # import a FormWeb export (or a publication folder)
./formpublisher run import-formweb             # import the site open in a running FormWeb, read-only (open another project in FormWeb first; formweb-projects lists them)
./formpublisher run routes SITE-ID             # the routes of one site
./formpublisher run revisions SITE-ID          # its revisions; diff SITE-ID shows what changed between two
./formpublisher run check SITE-ID              # the static checks (--deep for the browser run, --last for the stored result)
./formpublisher run build SITE-ID              # the deterministic site.zip and publish.json
./formpublisher run sign BUILD-ID --key NAME   # an Ed25519 signature; verify BUILD-ID checks it against your own keys
./formpublisher run targets                    # the six hosts
./formpublisher run prepare BUILD-ID --target netlify --target nginx
./formpublisher run mcp                        # MCP server on stdio; run mcp --check says what it offers
```

| Command | Does |
| --- | --- |
| `status`, `sites`, `routes ID` | the engine, the imported sites, one site's routes |
| `revisions ID`, `diff ID [--from R] [--to R]` | a site's revisions, and the files and routes that changed between two |
| `import PATH`, `import-formweb [--project ID]` | import an export, a `.fweb` project, a `.fpub` package, a folder, or the site open in FormWeb (any other saved project is refused: open it in FormWeb first) |
| `formweb-projects` | list the running FormWeb's saved projects, the open one first |
| `preview ID [--revision R]` | show a revision on the running engine's local preview host and print the addresses to open |
| `check ID`, `build ID`, `builds` | run the checks, build the package, list builds |
| `inspect BUILD`, `compare A B`, `reproduce BUILD` | a build's `publish.json` and signature state, the files changed from build A to build B, a rebuild that says whether the bytes match (exits 1 when they do not) |
| `fpub BUILD [--out FILE] [--force]` | save a build as a `.fpub` (the same bytes every time; `--force` replaces a file) |
| `sign BUILD`, `verify BUILD [--allow-unknown]` | sign, verify (exits 1 when invalid, and when the signer is not one of your keys unless `--allow-unknown`) |
| `keys`, `keys --create NAME`, `keys --export ID --to FILE [--force]`, `keys --import FILE [--name NAME]` | list keys and where each secret is kept, create one, export one to an encrypted `.pem` file (it asks for a passphrase of at least 8 characters), import one from such a file |
| `targets`, `prepare BUILD --target T [--include-model]`, `prepared BUILD` | list hosts, prepare a folder per host (FormWeb's model files left out unless `--include-model`), list what is prepared |
| `verify-prepared BUILD TARGET` | check that a prepared folder still matches its build (exits 1 when it does not) |
| `live-check ID --address DOMAIN [--build B] [--target T]` | after you deployed it yourself, read your public site and print one line per finding: DNS, certificates, `www`, http to https, the build's redirects, the 404, and whether it is this build (reads only; exits 1 on a warning or error) |
| `trash`, `trash restore ENTRY`, `trash delete ENTRY`, `trash empty --yes` | list the trash, move an entry back (`--to PATH` names the place when it is unknown; `--passphrase-stdin` reads one line for a locked key rebuilt from its `.pem`), delete one for good, empty it (refuses without `--yes`) |
| `receive-status` | the receive endpoint, the inbox folder and the last receipts |
| `templates [--fetch]`, `start TEMPLATE --to FOLDER` | the kept template list (`--fetch` reads it now), and a FormWeb project made from one |

Every command takes `--json`. The MCP server's tools work over the same routes; [`docs/mcp-tools.json`](docs/mcp-tools.json) is the generated list, with each tool's class. A tool is `read` (reads only), `data` (writes only inside FormPublisher's data folder or the engine's state) or `path` (writes to a path the person named).

| MCP tool | Class | Does |
| --- | --- | --- |
| `formpublisher_status`, `list_sites`, `site_routes` | read | read the engine, the sites and the routes |
| `list_revisions`, `diff_revisions` | read | read a site's revisions and what changed between two |
| `import_site`, `import_formweb_current` | data | import an export, a `.fweb`, a `.fpub` or a folder, or the site open in FormWeb (a `project` that is not the open one is refused: open it in FormWeb first) |
| `list_formweb_projects`, `receive_status` | read | read the running FormWeb's saved projects, the open one first; read FormWeb's Send to FormPublisher inbox and its last receipts |
| `preview_site` | data | show a revision on the local preview host and return its addresses; it opens nothing |
| `run_checks` | data | run the checks and store the result |
| `get_checks` | read | read the stored result |
| `build_package`, `reproduce_build` | data | build the package; rebuild it in a scratch folder and say whether the bytes match |
| `list_builds`, `inspect_build`, `compare_builds` | read | list builds, read one build's `publish.json` and signature state, compare the files of two builds |
| `save_fpub` | path | save a build as a `.fpub` at a path the person named (never replaces a file) |
| `list_keys` | read | list the signing keys and the id to pass to `sign_build` |
| `sign_build` | data | sign with a named key; marked destructive, as it replaces a build's earlier signature; no tool exports or imports a key |
| `verify_build` | read | verify a signature (the answer says whether the signer is one of the person's own keys: `known`) |
| `list_targets`, `get_prepared` | read | list the six hosts, read what is prepared |
| `prepare_publish` | data | prepare folders with their commands (`includeModel` keeps FormWeb's model files); marked destructive, as it replaces the target's previous folder (one with files of yours in it goes to the trash) |
| `verify_prepared` | data | check that a prepared folder still matches its build, keeping the verdict beside the folder |
| `check_live_site` | data | read the person's public site over the internet at the address they gave (the network; it uploads nothing) and keep the findings in the data folder |
| `list_trash` | read | read the trash |
| `restore_from_trash` | data | move an entry back to its recorded or inferred origin (no tool deletes) |
| `list_templates` | read | read the template list the person fetched |
| `start_from_template` | path | download one template (the network) and make a FormWeb project from it in a folder the person named |

The server follows MCP revision 2026-07-28 (it answers `server/discover`) and still answers the `initialize` handshake for 2024-11-05 to 2025-11-25, with the `mcp` package 2.3.0.

`.mcp.json`, `.codex/config.toml` and `.cursor/mcp.json` are already wired in this repo (each runs `node setup/mcp_launch.mjs`, which starts `formpublisher mcp`, or `formpublisher.bat mcp` on Windows), with the `formpublisher-harness` skill for driving the app and `formpublisher-skillset` for changing it. See [`AGENTS.md`](AGENTS.md).

## Demo

Home's Demos row lists four bundled sites, and Help > Demos has the same four. Three are the demo sites FormWeb ships, bundled here as FormWeb exported them, so one site can be followed through the family: "Lowlight" (a planetarium-show studio with scroll effects and page components), "Looking Back" (a photo essay on pictures of Earth from far away) and "Harbour Ferries" (a ferry operator with a fare calculator, routes and search). The fourth, "Northwind Notes", is a small sample with deliberate problems, so the checks have something to find. Each opens as its own site; when a release bundles a changed demo, opening it again adds the new version as a revision of the same site unless you built or prepared it. A quick tour walks Preview, Checks, Package and Publish. The photographs in the FormWeb sites are NASA pictures, except the Hubble Ultra Deep Field, which is ESA/Hubble's under CC BY 4.0 with its credit, and their fonts are under the SIL Open Font License; `NOTICE.md` lists every picture with the credit and terms its source states. To see the sample without installing anything, open [`demo/index.html`](demo/index.html) from disk in a browser: it shows the FormPublisher window in both themes driving the sample site through the device widths, with the checks, the package manifest and the six prepared folders taken from real runs of the engine (`demo/data/`). The sample's pictures are the owner's own work, Apache-2.0; `demo/MEDIA.md` lists their sources.

### Agents

```sh
./formpublisher agents install       # the same MCP server and skills for your account: Claude Code, Codex, Cursor and Antigravity (MCP servers only)
./formpublisher agents status        # what is installed, which servers, how many skills, whether formMCP is found
./formpublisher agents sync          # write docs/mcp-tools.json and mirror .claude/skills to .agents/skills
./formpublisher agents sync --check  # exits 1 on any drift, on a stated tool or command count the code does not have, or when the shared finder differs from its recorded hash, for CI
./formpublisher vendor --check       # exits 1 when the vendored FormWeb crates are out of step, for CI
python setup/dock_check.py           # exits 1 when frontend/src/dock differs from its MANIFEST.json, for CI
```

An installed app registers its own MCP server: run the engine program inside it with `agents install` (all four clients) or `agents install claude` (or `codex`, `cursor`, `antigravity`), and `agents status` to see the result. Each client then starts that engine program with `mcp`.

| Installed copy | Engine program |
| --- | --- |
| macOS | `/Applications/FormPublisher.app/Contents/Resources/engine/formpublisher-engine` |
| Windows (the default per-user install) | `%LOCALAPPDATA%\FormPublisher\engine\formpublisher-engine.exe` |
| Windows (MSI) | under Program Files; check the exact folder on your computer |
| Linux (deb or rpm) | `/usr/lib/FormPublisher/engine/formpublisher-engine` |

```sh
/Applications/FormPublisher.app/Contents/Resources/engine/formpublisher-engine agents install
/Applications/FormPublisher.app/Contents/Resources/engine/formpublisher-engine agents status
```

An AppImage cannot be registered by its path, which changes on every start, and the engine refuses with what to do: extract it once with `--appimage-extract` and run `squashfs-root/usr/lib/FormPublisher/engine/formpublisher-engine agents install`, or install the deb or rpm. From a checkout, `./formpublisher agents install` works as before.

The agent dock (View, Agent Dock) starts Claude Code, Codex, OpenCode, Grok Build, Cursor or Antigravity in a tab with FormPublisher's tools connected as the MCP entry `formpublisher_tab`, and Ollama with the model chosen in Preferences, Providers. The engine finds the programs itself; when one is missing from the list, install it, or point `FORMPUBLISHER_CLAUDE_BIN`, `FORMPUBLISHER_CODEX_BIN`, `FORMPUBLISHER_OPENCODE_BIN`, `FORMPUBLISHER_GROK_BIN`, `FORMPUBLISHER_CURSOR_BIN`, `FORMPUBLISHER_AGY_BIN` or `FORMPUBLISHER_OLLAMA_BIN` at it. `./formpublisher agents install opencode` registers the server for OpenCode in `~/.config/opencode/opencode.json`.

Two MCP servers are registered: `formpublisher` and `formmcp`, the Form family hub that reaches every installed Form app's own tools. formMCP is a separate app: when it is not installed, `formmcp` shows as failed or unavailable in your agent and everything else works.

## Under the hood

- **One engine:** a FastAPI engine on 127.0.0.1:8280 owns the imported sites and the data folder; the interface, the command line and the MCP server are thin layers over its routes.
- **Read-only toward FormWeb:** FormPublisher imports exports and folders and may read a running FormWeb's `/api/export`, `/api/access` and `/api/projects`; it never calls FormWeb's `/api/load` and never writes to FormWeb.
- **Loopback only:** the engine answers on 127.0.0.1 and refuses any other Host or Origin.
- **Only the window, the command line and the MCP server change things:** every request that is not a read needs a key the engine makes at each start (403 `forbidden` without it). A script in a previewed site cannot change anything, only the engine's own origin may use the desktop shell's commands, and the window is served with a Content-Security-Policy.
- **Keys in the password store:** a signing key's private half and every provider key live in the system password store through the family's shared key store, or, with no store, in an AES-GCM encrypted 0600 file whose key is kept apart from it (on Android, wrapped by the Android Keystore). Listing never touches them, a store that will not open is reported and never read as empty, and removing a key deletes its secret. Keys are managed only in Preferences.
- **A key for each agent tab:** a tab of the agent dock gets its own key, in a file only you can read and never on a command line; it works for the tools but not on the dock's own routes, and it ends with the tab. A plain shell gets none.
- **Shared modules, never edited here:** `frontend/src/dock/` (the dock, module 2.3.1) and `backend/app/services/agent_lookup.py` (the finder) are copied unchanged from FormVis and checked against their recorded hashes.
- **Zero flash:** every container exists in its final layout before the first paint, and the window is revealed once it is ready.
- **Inline icons, no libraries:** icons are inline `currentColor` SVG; colours, sizes and every `z-index` come from tokens.

<!-- formbench:start -->
## FormBench

<p>
  <a href="https://formai.tools/benchmarks/formpublisher/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://formai.tools/benchmarks/formpublisher/score-dark.svg">
      <img src="https://formai.tools/benchmarks/formpublisher/score.svg" alt="FormPublisher's current FormBench scores: Parity and Beyond" width="720">
    </picture>
  </a>
</p>

How FormPublisher compares with what it replaces and with its open rivals, check by check: [formai.tools/benchmarks/formpublisher](https://formai.tools/benchmarks/formpublisher/). The picture always shows the newest scores.
<!-- formbench:end -->

## Run it from source

**Requires:** Node 22.12 or newer, Python 3.12, git. Rust 1.97.0 (pinned in `src-tauri/rust-toolchain.toml`) and the Tauri prerequisites only for the desktop window, which runs on macOS 13 or newer on Apple silicon, macOS 14 or newer on Intel, Windows and Linux.

```sh
git clone git@github.com:nodemode-dev/formpublisher.git
cd formpublisher
./formpublisher_oc_install        # engine venv and interface packages
./setup/install_compiler          # builds formweb-core for .fweb projects (needs Rust; the install runs it when cargo is present)
./formpublisher                   # interface at http://localhost:5280, engine on 127.0.0.1:8280
```

`./formpublisher_oc_install` is the install (it installs the engine's packages from the hashed lock, `pip install --require-hashes -r backend/requirements.lock`), `./formpublisher` is the boot, and `./build_app` makes the desktop app start to finish and logs to `build_app.log`. After you change a requirements file, run `python setup/lock_requirements.py` and commit the locks. On Windows use `formpublisher_oc_install.bat`, `formpublisher.bat` and `build_app.bat`.

Ports and folders:

| Port | What |
| --- | --- |
| 5280 | interface (Vite, localhost only) |
| 5281 | Vite preview of a production build |
| 8280 | engine (`FORMPUBLISHER_PORT`) |
| 8281 | site host, serves the mounted site (`FORMPUBLISHER_HOST_PORT`) |

| Data folder | Holds |
| --- | --- |
| `sites/` | imported sites and their revisions |
| `checks/` | stored check results and deep-run thumbnails |
| `builds/` | packages: `site.zip`, `publish.json`, `site.zip.sig` |
| `prepared/` | the folders Publish writes, one per build and host |
| `inbox/` | sites FormWeb leaves for FormPublisher (`imported/` and `failed/` below it) |
| `keys/` | `index.json`, the signing keys' public halves; private halves are in the system password store (a private file here only where there is none) |
| `trash/` | removed items, each with a `.trash.json` record, restorable from Home |
| `logs/` | `engine.log`, the engine's log (rotates at 1 MB, 3 older files kept) |
| `agent-tabs/` | a folder for each open agent tab of the dock, readable only by you, with the tab's key (and its MCP entry, for programs that read one from a file); removed when the tab closes |
| `engine.json` | the running engine's app, port, pid, version and start time, so FormWeb finds it on any port |
| `engine.key` | the key the command line and the MCP server send with a change; readable only by you, new at every engine start, removed when the engine ends |

`./formpublisher serve` serves a production build from the engine alone, `./formpublisher desktop dev` opens the desktop window, and `./formpublisher doctor` checks the toolchain. `FORMPUBLISHER_HOME` moves the data folder (`~/FormPublisher` by default).

> [!IMPORTANT]
> **Status:** live, built and released for macOS, Windows and Linux. Importing from the site open in FormWeb needs FormWeb running on the same computer. Publish prepares folders but never uploads. The deep check needs Chrome and the optional `requirements-deep.txt`; `.fweb` projects need `formweb-core`.

**Contributing:** changes to FormPublisher come here as pull requests into `main`; changes to how a site is made or exported belong in FormWeb. See [`CONTRIBUTING.md`](CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) and [`AGENTS.md`](AGENTS.md). Report security issues privately as [`SECURITY.md`](SECURITY.md) describes.

## Repository

| Path | What it is |
| --- | --- |
| `frontend/` | the interface (vanilla TypeScript and Vite) |
| `backend/` | the FastAPI engine, the command line and the MCP server |
| `src-tauri/` | the Tauri 2 shell |
| `setup/` | install, build and agent scripts |
| `docs/` | the manual and its screenshots |
| `demo/` | the sample site, the three FormWeb demo sites (`sites/`) and the offline demo (`index.html`) |
| `.docs/wiki/` | the wiki pages |
| `assets/` | the app icon used by this README |

Docs: [`docs/MANUAL.md`](docs/MANUAL.md), [`.docs/wiki`](.docs/wiki) · Agents: [`CLAUDE.md`](CLAUDE.md), [`AGENTS.md`](AGENTS.md) · Changes: [`CHANGELOG.md`](CHANGELOG.md)

---

## Maintainers

| Maintainer | Role |
|---|---|
| [@nodemode-ai](https://github.com/nodemode-ai) | Owner |
| [@gbarnai](https://github.com/gbarnai) | Co-owner |

## License

FormPublisher is licensed under the GNU General Public License v3.0 ([`LICENSE`](LICENSE), SPDX `GPL-3.0-only`). Copyright 2026 NodeAgentc, Inc. Third-party notices: [`NOTICE.md`](NOTICE.md) (what each component is and why) and [`THIRD-PARTY-NOTICES.txt`](THIRD-PARTY-NOTICES.txt) (the full licence texts of everything that ships).
