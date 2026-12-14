---
name: site-architecture
description: "Use when planning or restructuring the Novalyx, Aqualyx or Glykéa shop sites: categories, product URLs, navigation, breadcrumbs, internal links, filters, FR/EN versions with hreflang, legal pages, or moving URLs/platform with redirects. Not XML sitemaps (seo-audit)."
---

# Site architecture (structure d'une boutique en ligne)

Adapted from coreyhaines31/marketingskills `skills/site-architecture` (MIT, © Corey Haines), rewritten standalone for Novalyx/Aqualyx/Glykéa: e-commerce only, hreflang FR/EN and the migration/redirect checklist inlined, platform/partner plugs removed.

Answer the user in French unless he asks otherwise.

Goal: a structure where a buyer finds any product in 3 clicks or less, search engines and AI assistants understand what each page is, and URLs never need to change.

## Before planning

Gather (ask only what isn't obvious from the repo or the user):
1. **Brand and catalogue**: number of products, real product types, variants (sizes, strengths, pack quantities).
2. **Buyers**: individuals, professionals (labs, pharmacies, institutions), or both; France only or EU/English buyers too.
3. **Current state**: new site or restructure? Which URLs already get traffic, backlinks or are printed somewhere (catalogue PDF, packaging, QR codes, TikTok bio)? Those must be preserved or redirected.
4. **Stack**: here React + Vite SPA with a prerender step, on Vercel (`vercel.json` holds rewrites; redirects go there too). Check what the prerender produces before deciding URL patterns.

## Shop hierarchy

| Level | What | Example |
|---|---|---|
| L0 | Home | `/` |
| L1 | Categories, key info pages | `/seringues`, `/livraison` |
| L2 | Products, subcategories, guides | `/produits/pochette-isotherme-insuline` |

Go as flat as the catalogue allows. A small catalogue (under ~50 products) rarely needs subcategories. Add a level only when a category has more than ~20–30 products or a nav dropdown passes ~20 items.

### Categories: by product type, never by health promise

- **Glykéa**: by type of supply: seringues, lingettes alcoolisées, patchs pour capteurs CGM, pochettes isothermes; optionally by usage moment that implies no outcome (« voyage », « au quotidien »). Not « équilibrer sa glycémie ».
- **Aqualyx**: by product and format: eau bactériostatique, other lab waters actually sold, formats/volumes, offers for professionals (devis, volumes).
- **Novalyx**: by research classification or compound family and format (lyophilisé, quantité en mg), plus documentation (COA library). **Never** categories by goal or benefit (« perte de poids », « récupération », « anti-âge », « muscle », « sommeil »): that is a human-use claim by structure.

A product can appear in several categories; it has one **primary** category that sets its breadcrumb.

### Example tree (Glykéa)

```
Accueil (/)
├── Seringues (/seringues)
├── Lingettes (/lingettes)
├── Patchs capteurs (/patchs-capteurs)
├── Pochettes isothermes (/pochettes-isothermes)
├── Produits (/produits/{slug})          ← every product, flat
├── Guides (/guides)
│   └── [Guide] (/guides/{slug})
├── À propos (/a-propos)
├── Aide (/aide)
│   ├── Livraison (/livraison)
│   ├── Retours (/retours)
│   └── Contact (/contact)
├── Panier (/panier)                     ← noindex
├── Mentions légales (/mentions-legales)
├── CGV (/cgv)
├── Confidentialité (/confidentialite)
└── Cookies (/cookies)
```

Novalyx adds a visible « Usage recherche uniquement (RUO) » page linked from the footer and every product page, and a COA library (`/certificats` or `/coa`), each COA linked from its product.

## URLs

### Rules
1. Readable words, lowercase, hyphens, no accents in slugs (`/pochettes-isothermes`, not `/Pochettes_Isothermes` or `/pochettes-isothermés`).
2. **Product URLs flat and stable**: `/produits/{slug}` (or `/products/{slug}` on an English-first site). Nesting products under categories (`/seringues/seringue-1ml`) breaks the URL when a product moves category; flat avoids that. The breadcrumb still shows the primary category.
3. Slug = product name + distinguishing attribute when needed (`{nom}-5-mg` style for a strength), no internal IDs, no dates.
4. One trailing-slash policy, enforced (Vercel `cleanUrls` / `trailingSlash` settings), and uppercase → lowercase redirect.
5. Short but descriptive. Don't stuff keywords.
6. Never change a live URL without a 301/308 redirect.

### Patterns

| Page | Pattern | Example |
|---|---|---|
| Home | `/` | `/` |
| Category | `/{categorie}` | `/lingettes` |
| Subcategory (if really needed) | `/{categorie}/{sous-categorie}` | `/eaux-laboratoire/bacteriostatique` |
| Product | `/produits/{slug}` | `/produits/lingettes-alcool-70-boite-100` |
| Guide | `/guides/{slug}` | `/guides/voyager-avec-son-materiel` |
| Help / legal | `/{page}` | `/livraison`, `/cgv` |
| Cart, account, checkout | `/panier`, `/compte`, `/commande` | noindex |

### Variants
- Variants with no separate search demand (colour, pack size): one product URL, variant chosen on the page; `?variante=` in the URL for sharing, canonical to the main product URL.
- Variants people search for separately (a different strength or volume, often a different reference): their own URL only if the page has genuinely distinct content (specs, COA, price). Otherwise one page.

### Filters and sort (faceted navigation)
- Filters and sort live in query params (`/seringues?volume=1ml&tri=prix`) so the state is shareable.
- Canonical of filtered pages points to the unfiltered category; don't link filter combinations in a way that creates thousands of crawlable URLs.
- If one filtered view has real demand, make it a proper subcategory with its own intro text.

### Out of stock and discontinued
- Temporarily out of stock: keep the page (200), show availability and a back-in-stock option.
- Discontinued with a replacement: 301 to the replacement. Without a close replacement: 301 to the category, or 410 if nothing relevant. Never redirect everything to home.

## Navigation

- **Header**: logo (→ home), 4–7 items max: main categories (or « Boutique » with a menu), Guides, Aide; cart and account icons at right; search if the catalogue justifies it. On mobile, the menu lists the same items; the cart stays visible.
- **Footer**: Boutique (categories), Aide (livraison, retours, contact, FAQ), Marque (à propos, guides), Légal (mentions légales, CGV, confidentialité, cookies, and for Novalyx the RUO page). Professional buyers: a « Professionnels / devis » link.
- **Breadcrumbs** on categories, products and guides: `Accueil > Pochettes isothermes > Pochette voyage 2 stylos`. Each segment clickable except the current page. Mark up with BreadcrumbList (schema-markup).

## Internal linking

1. No orphan pages: every product reachable from at least one category and listed in the XML sitemap.
2. Descriptive anchors (« nos lingettes alcoolisées »), not « cliquez ici ».
3. Product pages link to: primary category, 2–4 related or complementary products (real complements, e.g. seringues ↔ lingettes), the relevant guide, shipping/returns.
4. Guides link to the products they mention and back to their hub; product pages link to the guide.
5. **Hub and spoke**: one hub guide per big topic (e.g. « voyager avec son matériel du quotidien »), spokes linking back to it and to products.
6. Cross-brand links between Novalyx, Aqualyx and Glykéa only where truly useful to the visitor, never sitewide footer link blocks between the three domains. Keep Novalyx clearly separate from Glykéa (different audiences and risk profiles).

## FR/EN versions and hreflang

### Structure
- Recommended: French at the root, English in a subfolder: `/` and `/en/`, e.g. `/produits/{slug}` ↔ `/en/products/{slug}`. Subfolders keep one domain's authority; translated slugs are fine if mapped one to one.
- Every translated page has a real translation (not machine dump left unchecked), the right currency, VAT, shipping zones and legal pages for that audience.
- `<html lang="fr">` / `<html lang="en">` per page.
- Language switch links to the **equivalent page**, not the home page. Don't auto-redirect by IP or browser language; at most suggest the other version.

### hreflang rules
- Each page lists **all** its language versions **including itself**, with absolute URLs.
- Links are **reciprocal**: if FR points to EN, EN must point back to FR, or both are ignored.
- Use language codes (`fr`, `en`), optionally with region (`fr-FR`, `fr-BE`, `en-GB`) only if the content really differs by country.
- Add `x-default` for the fallback (usually the French home or a language chooser).
- Each version is canonical to itself (never canonical EN → FR).
- Only list indexable pages returning 200. Pages without a translation simply have no hreflang to the other language.
- Put the tags in the `<head>` of the prerendered HTML (or in the XML sitemap, one method consistently).

```html
<link rel="alternate" hreflang="fr" href="https://<domaine>/produits/pochette-isotherme-insuline" />
<link rel="alternate" hreflang="en" href="https://<domaine>/en/products/insulin-cooling-pouch" />
<link rel="alternate" hreflang="x-default" href="https://<domaine>/produits/pochette-isotherme-insuline" />
<link rel="canonical" href="https://<domaine>/produits/pochette-isotherme-insuline" />
```

Common hreflang mistakes: missing return link, relative URLs, wrong codes (`en-UK` instead of `en-GB`, `fr-FR` used for all French), pointing to redirected or noindex pages, canonical to the other language.

## Legal and trust pages (France/EU)

Required or expected for a French shop, reachable from the footer of every page: mentions légales, CGV (including the 14-day withdrawal right and its exceptions where they apply), politique de confidentialité, gestion des cookies, contact with a real address or email, livraison, retours. Novalyx: RUO conditions of sale and a visible RUO statement on every product page. Professional terms if B2B buyers have different conditions.

## Migration or URL change (redirect checklist)

Changing URLs or platform is an SEO event; losses come from missing redirects, lost metadata and broken internal links, rarely from the platform itself.

**Before**
1. Export every current URL with title, meta description, canonical, H1 and status (crawl, prerender output, or sitemap).
2. List the pages that matter: top pages by clicks and impressions (Search Console), sales, backlinks, and URLs printed offline (PDF catalogue, packaging, QR codes, bios).
3. Keep URLs if you can. The safest migration changes nothing visible in URLs.
4. If URLs change, build a one-to-one redirect map: old URL → closest new equivalent. No mass redirects to home. Avoid chains (A → B → C): point A straight to C.
5. Check what the new build carries over: titles, metas, canonical, hreflang, JSON-LD, images and alt text.

**At launch**
- Deploy redirects at the same moment as the switch (on Vercel: `redirects` in `vercel.json` with `"permanent": true`; place them so the SPA rewrite doesn't swallow them).
- Submit the new XML sitemap; keep the old one available briefly so engines see the redirects.
- Spot-check top pages: 200 status, content, title, meta, canonical, hreflang, schema, prices.
- Test analytics, consent banner, cart, checkout and confirmation emails.

**After**
- Search Console coverage and 404s daily for two weeks, then weekly; add missing redirects as they appear.
- Compare traffic page by page with the same period before. A short dip can be normal; a lasting drop on specific pages usually means a missing redirect or lost content.
- Update internal links to point to the new URLs directly instead of relying on redirects.
- Keep redirects in place for at least a year (ideally permanently).

## Output format

When delivering an architecture plan, in French:
1. **Page tree** (ASCII, as above) with URLs at each node.
2. **Visual sitemap** in Mermaid when useful:
   ```mermaid
   graph TD
       HOME[Accueil] --> CAT1[Seringues]
       HOME --> CAT2[Lingettes]
       HOME --> GUIDES[Guides]
       CAT1 --> P1[Produit]
       GUIDES --> G1[Guide voyage]
       G1 --> P1
   ```
3. **URL map table**: page, URL FR, URL EN, parent, nav location, priority, indexable yes/no.
4. **Navigation spec**: header items in order, footer columns, breadcrumb rules.
5. **Internal linking plan**: hubs and spokes, product ↔ guide links, related products.
6. **Redirect map** (if anything changes): old URL → new URL → status code.

## Guardrails

- Novalyx: no category, filter, URL slug, menu label or guide title that suggests human use, dosing, protocols, health, fitness or anti-aging benefits; RUO page and statement always linked.
- Aqualyx: no medical/injection framing in structure or labels.
- Glykéa: supplies, not treatment; no structure built on health outcomes; no medical advice pages.
- No fake urgency pages (permanent « dernière chance »), no doorway pages that only swap a city or keyword.
