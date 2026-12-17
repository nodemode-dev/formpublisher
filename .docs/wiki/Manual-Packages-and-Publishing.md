# Manual: Packages and Publishing

Building a package, signing it, saving it as a `.fpub`, preparing folders for a host, and checking the live site after you deployed. FormPublisher never uploads: you run the commands it shows. Back to [[User-Manual]].

## Package

**File > Package Site...** (Shift+Mod+B, or Package on the toolbar) opens the Package sheet:

1. It shows the check summary, then builds the revision into a package: `site.zip` and a manifest, publish.json, beside it. The same revision always gives the same bytes; building it again returns the same build.
2. **Signature**: choose a key (each shows where its secret is kept; a Verify only key is greyed out), type its passphrase if it is locked, then **Sign**. **Verify** checks the signature. The chip **Manage keys** opens Preferences, Signing keys (it reads Create a key in Preferences while you have none).

Verify can say:
- the signature is valid and by one of your keys;
- "Signed by a key you do not have.": the package is intact, but it does not show who made it;
- invalid, with the reason.

## The builds library

**View > Builds** (or Home > Builds) lists every build with its site, size and signature state. A row has Inspect, Download, Save as .fpub and Delete (to the Trash), and Choose for comparison: choose two and Compare builds lists the files that changed. Rebuilding a build to prove the bytes match is on the command line and in MCP (`reproduce`).

**Save as .fpub** writes one file holding the package, its manifest and its signature. Another FormPublisher opens it like a site export and restores the build after checking every size, hash and the signature.

## Publish

**File > Publish Site...** (or Publish on the toolbar or in the Package sheet) prepares a folder per host:

1. **Build**: pick a build of the open site (the latest is selected); with none, Build now makes one.
2. **Hosts**: tick Static zip, Netlify, Cloudflare Pages, Vercel, GitHub Pages and nginx, or Select all. Press **Prepare**.
3. **Keep FormWeb's model files**: off by default; hosts do not need them.
4. **Prepared folders**: one panel per host with the folder path (Reveal opens it, Copy path copies it), the commands to run (each with a copy button), notes and warnings, **Verify** (checks the folder still matches the build) and **Remove** (to the Trash).

A host that cannot do something says so under Warnings; for example GitHub Pages has no server redirects. **Help > Host It Yourself** opens the hosting guide: domains, forms, analytics and each host step by step.

## Live site

After you deployed a folder yourself, the **Live site** part at the bottom of the Publish sheet reads your public site and says what to fix:

1. Type the address (a domain such as `example.com`) and pick the host.
2. Press **Check the live site** and confirm the dialog, which names both addresses it will read (the bare domain and the `www.` one).
3. Read the findings: DNS, the certificate, HTTPS, redirects, the 404 page and whether the files match your build. Read the guide opens the hosting guide at the part to read.

It uploads nothing and sends nothing else. It runs only when you press the button.

## Saving on Android

On Android, downloading a build, its `site.zip` or a `.fpub` opens Android's save sheet (ACTION_CREATE_DOCUMENT): pick the folder, SD card or cloud provider. Prepared folders stay inside the app ([[Manual-Android-and-Touch]]).

## Related

[[Packages-and-Signatures]] · [[Publishing]] · [[Hosting]]
