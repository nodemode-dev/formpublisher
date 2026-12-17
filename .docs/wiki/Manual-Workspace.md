# Manual: The Workspace

The parts of the FormPublisher window. Back to [[User-Manual]].

## Home

Home is the start page (File > Home, Alt+Mod+H, the brand in the titlebar, or the plus button of the tab strip). Its side panel lists:

- **Start**: a drop zone for a FormWeb export, your recent sites and the demos.
- **Recent sites**: your sites, newest first. When a site arrives while the list is showing, the cards stay still and a row says how many arrived; Show re-sorts.
- **Builds**: the library of builds (also View > Builds).
- **Trash**: removed sites, builds, keys and prepared folders.
- Your open sites, the three ways to import (Open zip, Open folder, Import from FormWeb), Local only and Preferences.

Escape, or a site under Open sites, goes back to the open site. Home sits under the titlebar, so the menus and Preferences keep working over it.

## The window

| Part | What it is |
| --- | --- |
| Titlebar | The menus (Windows and Linux), the site's name, the theme button, Preferences, the dock button |
| Tabs | One tab per open site; File > Close Tab (Mod+W) closes it |
| Toolbar | Device, Zoom, Theme, Motion and Network for the preview, the route field, Package and Publish ([[Manual-Preview-and-Checks]]) |
| Routes strip | The site's routes as cards with thumbnails and status marks. Drag its edge to resize, or fold it to a rail |
| Stage | The live preview of the selected route |
| Inspector | The selected route's details |
| Bottom panel | Problems, Console and Network (View > Problems, Console, Network) |
| Agent dock | Terminal and agent tabs (View > Agent Dock, Mod+J) ([[Manual-Assistant-and-Agents]]) |
| Status bar | The number of routes and other short status |

View > Routes (Mod+[), Inspector (Mod+]) and Bottom Panel show and hide the three panels. Each separator can be dragged, or focused with Tab and moved with the arrow keys; a double click puts it back to its default size. The window remembers the sizes.

## Theme, density and size

- **View > Toggle Theme** switches between light and dark; Preferences, Interface has all 26 themes and the accent colour.
- **View > Density**: Compact, Regular or Comfortable.
- **View > Zoom In** (Mod+=), **Zoom Out** (Mod+-), **Actual Size** (Mod+0) change the interface size, 50 to 200%.
- **View > Use the Desktop's Titlebar** (Linux) gives the titlebar back to your desktop, with the menus in a row under it.

## Finding commands

**View > Find a Command...** (Shift+Mod+P) opens the command palette: type a few letters of any command and press Enter. The menus also work from the keyboard: F10 opens File, and on Windows and Linux a lone Alt focuses the menu bar.

## Trash

Removing a site, a build, a signing key or a prepared folder moves it to the Trash; nothing is deleted at once. Home > Trash lists the entries newest first. **Restore** puts one back where it came from; **Delete for good** and **Empty Trash** ask first. If the original place is taken or unknown, a Restore from the trash dialog asks for a name (and for a passphrase when a locked key needs one). A signing key in the Trash keeps only its public half, so a restored key can verify but not sign.

## Related

[[Manual-Keyboard-Shortcuts]] · [[Manual-Settings]]
