# Manual: Sites, Templates and Revisions

Getting a site into FormPublisher, starting one from a template, and seeing what changed between versions. FormPublisher only reads what FormWeb makes; it never changes FormWeb or the site open there. Back to [[User-Manual]].

## Importing a site

| Way in | How |
| --- | --- |
| A site export (`site-export.zip`) | Drop it on Home, or File > Open Zip... (Mod+O) |
| A FormWeb project (`.fweb`) | The same: Open, the file picker or a drop. FormPublisher compiles it with its own copy of FormWeb's engine |
| A FormPublisher package (`.fpub`) | The same; it is checked (sizes, hashes, signature) before anything is written ([[Manual-Packages-and-Publishing]]) |
| A publication folder | File > Open Folder... (Shift+Mod+O) and choose FormWeb's publication folder |
| The site open in FormWeb | File > Import from FormWeb..., with FormWeb running on this computer. Only the project open there can be imported: to import another saved project, open it in FormWeb first |
| Send to FormPublisher from FormWeb | FormWeb hands the site over directly. When FormPublisher is closed, FormWeb leaves it in FormPublisher's inbox and it is imported at the next start |

The site opens in a tab. Its routes (each page in each language) are listed in the routes strip, with the count in the status bar. Site > Reload Routes (Mod+R) reads them again; Site > Reveal Site Folder opens the site's folder (desktop only); Site > Remove Site... moves it to the Trash.

**Arriving sites.** Preferences, FormWeb has two switches, both off by default: Check a site when it arrives, and Build a site when it arrives. A toast with Open appears when a site arrives.

## Revisions

A site that arrives again from the same FormWeb project gains a revision instead of becoming a new site. Home's site card shows "N revisions"; press it to open the Revisions dialog (the site's panel also has a Revisions tab). The list shows each revision's time and file count and, from the second on, how many files were added, removed and changed. Pick two with From and To to see the files and routes that changed.

## Templates

1. File > Start from a Template... (or Home).
2. Press **Get the templates**. Nothing is fetched until you do; the list comes from the public formai-templates repository at a fixed release.
3. Each card shows a preview, the site type, the name, the description, the size, the licence and the credit. Press Start a site from this.
4. Choose a folder. FormPublisher downloads that one template, keeps it only when its SHA-256 matches, and writes a FormWeb project there.
5. Then Edit in FormWeb, or publish it here.

Check again reads the list anew. When something does not match its hash, nothing is kept and the sheet says so.

## The demos

Home's Demos section and Help > Demos list four sites: Lowlight (a planetarium studio with scroll effects and page components), Looking Back (a photo essay on pictures of Earth from far away), Harbour Ferries (a ferry operator with a fare calculator, routes and search) and Northwind Notes (a four page product site with problems for the checks to find). Each opens as its own site; nothing of yours is changed.

## Related

[[Manual-Preview-and-Checks]] · [[Importing-Sites]] · [[Templates]]
