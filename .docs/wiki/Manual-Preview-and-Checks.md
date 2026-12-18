# Manual: Preview and Checks

Looking at a site the way visitors will, and finding what to fix before you publish. Back to [[User-Manual]].

## The preview

Opening a site shows the selected route in the stage, served the way a production static host serves it, on its own address, so the site cannot reach FormPublisher. Pick a route in the routes strip, or type its path in the toolbar's route field and press Enter.

The toolbar's dropdowns change only the preview:

| Dropdown | Options |
| --- | --- |
| Device | Desktop 1440 x 900, Laptop 1280 x 800, Tablet 834 x 1112, Phone 390 x 844, Custom (type a width and height; Rotate swaps them) |
| Zoom | Fit, 50%, 75%, 100% |
| Theme | Auto, Dark, Light (the site's own light or dark look) |
| Motion | Auto, Reduce |
| Network | None, Fast, Slow |

In a narrow window the toolbar shortens its labels in stages and Package and Publish show only their icons; nothing is hidden.

## Checks

| Command | What it does |
| --- | --- |
| Site > Run Checks | The static checks on the site's files, offline: broken links and anchors, missing assets, redirect loops and chains, sitemap and robots, titles, descriptions and language, image sizes and alternative text, headings, outside requests, forms that cannot work on a static host, analytics, file and page budgets, canonical links, Open Graph, JSON-LD, hreflang, the favicon, the 404 page, link names and field labels |
| Site > Run Deep Checks | Opens each route in the Chrome or Microsoft Edge you already have, at 1440 and 390 wide with a slow processor and network, and reports console errors, page errors, failed requests, outside requests, layout shift and sideways overflow. Desktop only |

**Live checks** run while you preview: console errors and page errors, failed requests, layout shift and sideways overflow become problems at once.

## Problems

The bottom panel's **Problems** tab (View > Problems) lists what the checks found, one row per problem, with its severity (error, warning or info), the route and a fix. Filter by severity and by tier with the two filters at the top. A row's fix may point to the hosting guide, for example Forms when a form would post to an address that does not answer on a host. **Console** and **Network** show the preview's console and requests.

When no browser can be started for the deep check, its row has an **Open Preferences** button that opens Preferences, Checks, where you can set the browser's path.

## Related

[[Manual-Packages-and-Publishing]] · [[Checks]] · [[Preview]]
