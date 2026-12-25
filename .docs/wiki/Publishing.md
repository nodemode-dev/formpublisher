# Publishing

Publish prepares a package for a host. It writes a folder and shows the exact commands to run. FormPublisher never uploads anything: running the commands is up to you.

## The sheet

Open it from the toolbar's Publish button, from the Package sheet's Publish button or from the command palette (`publish.open`). Pick a build (the latest is selected; Build now makes one when there is none), tick the hosts and press Prepare. Each prepared host gets a panel with its folder (Reveal, Copy path), its commands (each with a copy button), notes and warnings, Verify and Remove. The sheet remembers what is prepared for a build when you close and reopen it. Host cards have a fixed height, so the sheet holds still while it fills; the name Static zip translates, and the brand names stay as written.

## The six hosts

Every folder is written from the build's own `site.zip`, never from the live site folder, and the same build always gives the same bytes.

| Host | Writes | Commands |
| --- | --- | --- |
| Static zip | `site.zip`, `publish.json`, `SHA256SUMS`, `README.txt` | `unzip`, `python3 -m http.server` |
| Netlify | A site folder with `_redirects` (and a `/* /404.html 404` rule when the site has a 404 page) and `_headers` | `npx netlify-cli@27 deploy --dir site`, with `--prod`, and `dev` |
| Cloudflare Pages | A site folder with `_redirects` and `_headers`; no 404 rule, Pages serves 404.html itself | `npx wrangler@4 pages project create` the first time, `npx wrangler@4 pages deploy site`, and `pages dev` |
| Vercel | A site folder with a vercel.json | `npx vercel@66 deploy site`, with `--prod`, and `dev` |
| GitHub Pages | A site folder with `.nojekyll`, a 404.html that also follows folder redirects, redirect pages (a script that keeps the query and hash, with a meta refresh as the fallback), and a workflow, pages.yml, in the prepared folder's .github/workflows | `git` for a `gh-pages` branch, or the workflow |
| nginx | A site folder with formpublisher.conf, nginx-test.conf and nginx-check.sh | `sh nginx-check.sh`, and `docker run` with `nginx:stable` |

A FormWeb 404 page exported as 404/index.html counts as the site's 404 and is also written as 404.html. A host that cannot represent something says so under Warnings: GitHub Pages has no server redirects and ignores custom headers, so each one is named, never dropped silently.

FormWeb 0.19.7 exports splat redirects (for example /blog/* to /docs/:splat) and a root 404.html. Netlify and Cloudflare Pages write the splat into `_redirects`, Vercel as `:path*` in vercel.json, and nginx as a regex `location` that serves a page that exists and redirects only the rest. GitHub Pages has no server redirects, so a small script at the top of 404.html follows splats under the site's base path (the status is the 404 page's); with scripts off, a visitor at a splat address sees the 404 page, because only the script follows these redirects; exact ones become redirect pages that keep the visitor's query and hash. For older exports with only 404/index.html, every target writes it as 404.html with its URLs made root-absolute and says so in its notes. Static zip stays byte for byte. An export without `site.formweb.json` and `asset-access.json` still imports, and GitHub Pages then takes its base path from the 404 page's canonical link and says so in its note. Redirects to other sites (a hand-edited `redirects.json`; FormWeb refuses them) keep their full URL on every target, and nginx redirects keep the query string unless the target has its own.

Where `nginx` is installed, preparing and verifying the nginx target run `nginx -t` on the prepared config; verify answers `nginx` with `ran`, `ok`, `version` and `output`, and a failure is a problem row. A second pass points every `listen` line at a free loopback port, so a bad listen parameter fails too (`listen` with `ran`, `ok` and `output`; skipped when no port is free). The folder's own `sh nginx-check.sh` (the script is also executable on its own) runs `nginx -t` on a scratch copy with unix sockets, then again with each listen line on a loopback port (`NGINX_CHECK_PORT` sets the first one; it retries the next base up to five times on "Address already in use" and then says the listen lines were not checked), so it needs no root, no IPv6 and no network. Prepare the nginx folder again after updating from 0.1.7 or 0.1.8, or from 0.15.1 or earlier when the site has a splat redirect. Host descriptions, notes, warnings and command labels read in the interface language.

## FormWeb's model files

A FormWeb site carries `site.formweb.json` and `asset-access.json`. Hosts do not need them, so the site folder of each host is written without them. Tick Keep FormWeb's model files in the sheet (`--include-model` on the command line, `includeModel: true` in the MCP tool) to keep them for that prepare. Prepared panels show "Left out: ...", results list `leftOut`, and Verify knows what was left out. `site.zip` is unchanged and still holds both files, so the option affects the five host folders that have a site folder, not the Static zip.

## Verify and remove

Verify re-reads the folder and checks each file against the hashes in `publish.json`, and the host's own files against a fresh prepare. A file you added, such as a `CNAME`, is listed without failing the check, and a `.git` folder is not listed. Problem rows and refusals read in the interface language, with paths and nginx's messages left as they are. The last verify result of each host is kept beside the prepared record (a hidden TARGET.verify.json file, outside the host folder) with its time. `GET /api/publish/BUILD` returns it as `verified`, and the sheet shows the verdict, its problem rows and the time again after you reopen it, reload or restart the engine. Preparing a host or removing it clears that host's result. Remove moves the folder to the data folder's trash, where Home's Trash page can restore it. Preparing again replaces the folder; one holding files you added or changed goes to the trash instead of being deleted. Folders live in the data folder under prepared, then the site, the build and the host.

## Receive from FormWeb

FormWeb's Send to FormPublisher posts a `site-export.zip` to `POST /api/receive/formweb` on this computer (headers `X-FormWeb-Version`, and optionally `X-FormWeb-Site-Name` and `X-FormWeb-Project`). Other addresses are refused. When FormPublisher is closed, FormWeb writes the file into the inbox folder in the data folder; every `*.zip` or `*.fweb` there is imported when the engine starts and every 5 seconds after, and moved to the inbox's imported folder or, with a reason, to its failed folder. FormWeb also writes a NAME.zip.json beside the zip with `siteName`, `project` and `version`, so an inbox arrival has a name and a later arrival of the same project adds a revision (the file moves with the zip). The window shows a toast with Open and adds the site to Recent. Two switches in Preferences, both off by default, run the static checks and then a build on every site that arrives (`receive.autoCheck`, `receive.autoBuild`). A site that arrived again lists its revisions and what changed on Home's site card and in its panel (`./formpublisher run revisions`, `diff`). `./formpublisher run receive-status` reports the endpoint, the inbox and the last receipts.

## After you deployed

The hosting guide, `docs/HOSTING.md`, has the steps for each host, your domain and HTTPS. The Live site part at the bottom of the sheet then reads your public site at the address you give and says what to fix. See [Hosting](Hosting).

## The same steps for agents

`./formpublisher run targets`, `prepare BUILD --target T` and `prepared BUILD`, or the MCP tools `list_targets`, `prepare_publish` and `get_prepared`. See [[Agents-and-MCP]].
