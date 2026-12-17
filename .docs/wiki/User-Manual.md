# User Manual

This is the FormPublisher user manual in short: how to take a site made in FormWeb, check it, package it and get it ready for a host, written for the person publishing rather than for a developer. The full reference is `docs/MANUAL.md` in the repository, also inside the app as **Help > Documentation**, and the hosting guide is `docs/HOSTING.md` (**Help > Host It Yourself**). These pages follow that manual and are checked against the menus in the code (v0.14.1). On a Mac read Cmd for Mod; elsewhere Ctrl.

FormPublisher never uploads anything. It writes a folder for your host with the exact commands to run, and after you deployed, it can read your public site and say what to fix.

## The menus

| Menu | What is in it | Page |
| --- | --- | --- |
| File | Home, Start from a Template..., Open Zip..., Open Folder..., Import from FormWeb..., New Window, Close Tab, Package Site..., Publish Site..., Preferences... | [[Manual-Sites-and-Templates]], [[Manual-Packages-and-Publishing]] |
| Edit | Undo, Redo, Cut, Copy, Paste, Select All (in text fields) | [[Manual-Workspace]] |
| View | Builds, Find a Command..., Toggle Theme, Density, Use the Desktop's Titlebar (Linux), Routes, Inspector, Bottom Panel, Agent Dock, Assistant, Zoom In, Zoom Out, Actual Size, Problems, Console, Network | [[Manual-Workspace]] |
| Site | Run Checks, Run Deep Checks, Reload Routes, Reveal Site Folder, Remove Site... | [[Manual-Preview-and-Checks]] |
| Window | Minimize, Maximize, Full Screen | [[Manual-Workspace]] |
| Help | Documentation, Host It Yourself, Keyboard Shortcuts, Demos, About formpublisher | this page |

On macOS the menus are in the menu bar at the top of the screen, with Preferences in the app menu. On Windows and Linux they are in FormPublisher's own titlebar.

## Pages of this manual

- [[Manual-Workspace]]: Home, the window's parts, the menus, the command palette, Trash
- [[Manual-Sites-and-Templates]]: importing a site, FormWeb, templates, revisions, the demos
- [[Manual-Preview-and-Checks]]: the preview toolbar, the static, live and deep checks, Problems
- [[Manual-Packages-and-Publishing]]: building, signing, `.fpub` files, the Publish sheet, the live-site check
- [[Manual-Assistant-and-Agents]]: the Assistant, providers, the agent dock, outside agents
- [[Manual-Settings]]: every Preferences panel
- [[Manual-Android-and-Touch]]: the Android app
- [[Manual-Keyboard-Shortcuts]]: every shortcut and how to change them

## Common tasks

**Publish a FormWeb site to Netlify**
1. In FormWeb, export the site (`site-export.zip`), or use Send to FormPublisher.
2. In FormPublisher, drop the zip on Home (or File > Open Zip..., Mod+O).
3. Site > Run Checks, and fix what the Problems tab lists in FormWeb.
4. File > Package Site... (Shift+Mod+B) builds the package; sign it if you have a key.
5. File > Publish Site..., tick Netlify, then Prepare. Copy the commands shown and run them yourself.
6. After deploying, use Live site in the same sheet to read your public site and see what to fix.

**Start a new site from a template**
1. File > Start from a Template..., then Get the templates.
2. Pick one and choose a folder; FormPublisher writes a FormWeb project there.
3. Edit it in FormWeb, then import it here.

**Check a site on a phone size**
1. Open the site, then pick Phone 390 x 844 in the toolbar's Device dropdown.

**Get something back from the Trash**
1. File > Home, then Trash, then Restore on the row.

## When something goes wrong

- The window cannot reach the engine: restart the app, or from source run `./formpublisher doctor`.
- The desktop app says it could not start: the dialog says why and where the log is.
- An import is refused: the message names the reason.
- The deep check says no browser was found: install Chrome or Edge, or set it in Preferences, Checks.

More for developers on [[Troubleshooting]].
