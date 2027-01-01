---
name: indexing-rendering
description: Use when a Novalyx, Aqualyx or Glykéa page is missing from Google or Bing, Search Console shows "Détectée/Explorée, actuellement non indexée", soft 404, "Exclue par noindex" or duplicate/canonical issues, when an old or wrong address shows an error page, when a product is renamed or removed (redirect or 404?), or before changing scripts/prerender.mjs, vercel.json rewrites/redirects, robots.txt or the sitemap. Checks what crawlers and AI bots really receive from the React/Vite shop (prerendered HTML vs. JavaScript-only content).
---

<!--
Adapted from kostja94/marketing-skills — skills/seo/technical/rendering-strategies and skills/seo/technical/indexing
(MIT License, © kostja94). Merged and rewritten for the Novalyx / Aqualyx / Glykéa shops
(React 18 + Vite SPA, scripts/prerender.mjs, Vercel). Next.js/RSC parts, project-context files and
external companion repos removed; all rules inlined.
-->

# Indexing & rendering — what Google and AI bots really see

The shop is a React SPA. Visitors get the full app, but **crawlers that do not run JavaScript**
(most AI bots: GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot; link-preview bots of WhatsApp,
Telegram, TikTok, Facebook) only read the **first HTML the server sends**. Google runs JavaScript,
but later and not always. So anything important must be in that first HTML.

On this repo the first HTML comes from `npm run build`:
`vite build` → `vite build --ssr src/entry-server.jsx` → `node scripts/prerender.mjs`, which writes
one HTML file per route (`ROUTES` in src/App.jsx + `/produit/<id>` for every product) with its
title, description, canonical, Open Graph, JSON-LD and the rendered page content, then `sitemap.xml`
and an IndexNow ping (production only). Vercel serves `dist/<route>.html` (cleanUrls).

## 1. Always check three layers (never judge from source code alone)

1. **Source** — src/App.jsx: is the text rendered on the server render path, or only after a
   `useEffect`, a fetch to /api, a click, or a `typeof window` check? Those parts are missing from the
   prerendered HTML.
2. **First HTML** — what the server sends before JavaScript:
   ```bash
   curl -sSL -D - -o /dev/null https://novalyxresearch.com/produit/glp3rt | head -5        # status, redirects
   curl -sSL https://novalyxresearch.com/produit/glp3rt | grep -oE '<title>[^<]*|rel="canonical"[^>]*|name="robots"[^>]*|<h1[^>]*>[^<]*'
   ```
3. **Rendered page** — after JavaScript (Playwright, see webapp-testing, or Search Console
   "Inspection de l'URL" → "Tester l'URL en direct" → HTML affiché).

Report separately: **observed** (what layer 2/3 actually show), **inferred** cause, **proposed** fix,
**not verified** (what you could not test).

## 2. What must be in the first HTML of every public page

- one `<title>` and meta description specific to the page (from `getSeo` / `productSeo`);
- `<link rel="canonical">` pointing to the page's own clean URL (no trailing slash, no parameters);
- the H1 and main text, prices and "à venir"/"en stock" status that match the live shop
  (prices come from the same data as api/checkout.mjs — see add-product);
- real `<a href="/...">` links to catalogue, products and legal pages (an `onClick` on a `div` is not a link for a bot);
- the JSON-LD written by prerender.mjs (Product + BreadcrumbList, Organization/WebSite on `/`,
  Article on guides — details in schema-markup);
- RUO notice on Novalyx pages; no health claim on Glykéa pages — bots read it too.

Tabs, accordions (FAQ) and carousels are fine **if the text is already in the HTML** and does not need a
click to load from /api.

Never serve different content to bots than to visitors ("dynamic rendering"/cloaking). The prerendered
HTML must be the same page React then shows.

## 3. Search Console statuses → likely cause on this shop

| Status (GSC, FR) | Likely cause here | Fix |
| --- | --- | --- |
| Détectée, actuellement non indexée | new site, few links to the page | link it from home/catalogue/guides; keep it in sitemap; wait |
| Explorée, actuellement non indexée | thin or near-duplicate page (e.g. many "à venir" products with the same text), content only after JS | unique text per product in the first HTML; merge very thin pages |
| Exclue par la balise noindex | route added to `NOINDEX` in prerender.mjs | remove if it is a page that should sell |
| Soft 404 | status 200 on an empty/error-looking page | real 404 for missing URLs, real content for valid ones |
| Page en double / Google a choisi une autre canonique | URL variants (`/faq/`, parameters, www) | canonical to the clean URL; permanent redirect (308/301) for www → apex |
| Introuvable (404) on a URL that used to exist | product renamed or removed | 301 redirect to the replacement (see §4) |

`site:` search counts are not proof of indexing; use Search Console. Don't spam "Demander une indexation".

## 4. Renamed, removed or wrong addresses

- **Renamed product / moved page** → permanent redirect **on Vercel**, in `vercel.json`:
  ```json
  "redirects": [ { "source": "/produit/ancien-id", "destination": "/produit/nouvel-id", "permanent": true } ]
  ```
  A redirect written in React (`history.replaceState`) does **not** work for a URL that has no
  prerendered file: Vercel answers 404 before the app loads. One hop only; never send all old URLs
  to the home page.
- **Product removed with no replacement** → let it return 404 (or 410), remove internal links; it leaves the
  sitemap automatically when it leaves `PRODUCTS`.
- **Page that should stay reachable but not be in Google** (thank-you page, test page) → add the route to
  `NOINDEX` in prerender.mjs (writes `noindex` and drops it from sitemap). Do **not** also block it in
  robots.txt, or Google can never read the noindex.
- **Wrong address typed by a visitor** → should show a branded 404 page (link to catalogue, FR/EN) with
  a real 404 status: a `404.html` in `public/` is served by Vercel for unknown paths. Never answer 200.
- Domain variants: `www.` and `http://` must redirect **permanently** (308/301) to
  `https://novalyxresearch.com` (set "Redirect to … (308)" in Vercel → Domains). A 307 is temporary.

Safe de-indexing order: (1) keep the URL reachable with `noindex`, (2) wait until Search Console shows it
removed, (3) only then block in robots.txt if needed. The GSC "Suppressions" tool only hides for ~6 months.

## 5. robots.txt, sitemap, IndexNow

- `public/robots.txt`: block only paths with no search value (cart, checkout). Never block `/assets/`
  (JS/CSS) or `/products/` (images) — Google needs them to render. AI bots: see ai-seo before changing.
- `sitemap.xml` is rebuilt at each deploy from `routes` minus `NOINDEX`; it must list only canonical,
  200, indexable URLs. Check the count after adding pages: `curl -s https://novalyxresearch.com/sitemap.xml | grep -c '<loc>'`.
- IndexNow (Bing, Copilot, Yandex) is pinged by prerender.mjs on production deploys; the key file is
  `public/53fa60a07357d4430576423c5ea1ef65.txt` — don't delete it.
- **Google Indexing API is only allowed for job offers and livestreams**; never use it for shop pages.

## 6. Other brands' sites (Aqualyx, Glykéa)

Same checks apply whatever the stack: curl the first HTML, look for title/canonical/H1/robots, check that
unknown URLs return 404 and that www/http redirect permanently. If a site is a pure client-side SPA with
no prerender, product text is invisible to AI bots and link previews — propose prerendering the
acquisition pages first (home, catalogue, products, guides).

## 7. Guardrails

- Don't change vercel.json, robots.txt, prerender.mjs or domain settings without the founder's go-ahead;
  describe the change and its effect first.
- After any change: `npm run build` must succeed locally, then check the live URLs with curl after the
  Vercel deploy (status, canonical, title) and the sitemap count.
- Report to the founder in short French lines, phone-readable: what is wrong, which URL, the fix.

## Primary references

- Google Search Central — JavaScript SEO basics: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- Google — Dynamic rendering (deprecated): https://developers.google.com/search/docs/crawling-indexing/javascript/dynamic-rendering
- Google — Page indexing report: https://support.google.com/webmasters/answer/7440203
- Google — Block indexing with noindex: https://developers.google.com/search/docs/crawling-indexing/block-indexing
- Google — HTTP status codes and redirects: https://developers.google.com/search/docs/crawling-indexing/http-network-errors
- Google — Indexing API eligibility: https://developers.google.com/search/apis/indexing-api/v3/quickstart
- Vercel — redirects in vercel.json: https://vercel.com/docs/project-configuration#redirects

Related skills: seo-audit, schema-markup, site-architecture, ai-seo, react-performance, webapp-testing, add-product.
