---
name: content-commerce
description: Use when adding or improving guides, articles or a blog on the Novalyx, Aqualyx or Glykéa shops so they bring buyers, not just visits: choosing buyer-intent topics, embedding live product cards (price and stock read from the shop, never typed by hand), internal links, UTM tags, Article schema, FR/EN/DE/NL versions, and measuring which article leads to orders. Brand limits (RUO, no health claims, no dosing) included.
---

# Content commerce (shoppable guides)

Adapted from `content-commerce` in finsilabs/awesome-ecommerce-skills (MIT licence). Rewritten for the shop's custom React/Vite front with SSR prerender on Vercel (`src/App.jsx`, `src/entry-server.jsx`, `scripts/prerender.mjs`): Shopify/WooCommerce/page-builder and headless-CMS parts removed; brand guardrails, French/EU rules and multilingual handling added. Works standalone.

## When it is worth it
- A topic people search **before buying** (comparison, how to choose, how to store, how to read a document, what to pack) and where a shop product is the natural answer.
- The shop has few indexable pages beyond products; guides give Google and AI answers something to cite (see ai-seo, seo-audit).
- Not worth it: news posts, generic wellness content, anything that only a medical professional should answer.

## Step 1 — Pick topics with buying intent (per brand)
- **Novalyx (research use only)**: how to read a COA/HPLC/MS report, storage and handling of lyophilised material in the lab, purity and identity testing methods, lot traceability, choosing a supplier with third-party testing. The shop already has the "Lire un COA en 5 minutes" guide box (`GuideBox`): reuse that angle. **Never**: dosing, reconstitution volumes for injection, protocols, effects in humans or animals, "results", before/after, cycles.
- **Aqualyx**: differences between water grades (bacteriostatic, sterile, distilled, deionised) for lab use, storage after opening, shelf life, how to read a label/lot. No injection instructions, no peptide reconstitution guide.
- **Glykéa**: practical daily organisation (travel checklist for supplies, keeping a cooling pouch cool, storing wipes and syringes, protecting a sensor under clothes or during sport). No medical advice, no claims that a product improves glucose control or prevents complications, always "suivez les recommandations de votre professionnel de santé".
Score each idea: search intent (buy/compare = high), product fit, can we write it truthfully from our own knowledge, compliance risk. Start with the top 3.

## Step 2 — Article structure that sells honestly
1. Answer the question in the first 2–3 sentences (what AI and Google quote).
2. Useful body: steps, checklist, table, real photos of the real products (product-images rules).
3. **First product card within the first ~400 words**, where the product truly fits; one more near the end. Max 2–3 cards per article.
4. Short FAQ (3–5 real questions), sources linked when facts are cited.
5. Byline (founder name or brand), date written / updated.
Write in French first, with copywriting and copy-editing rules; then EN, DE, NL.

## Step 3 — Live product cards in the React shop
- Build one `ProductCard` component that takes a **product id only** and reads name, image, price, kit tiers and stock from the **same data the shop already uses** (the product list, `PRICES`, stock from `/api/stock`). Never type a price or "en stock" into article text: prices change and a stale price in an article is a misleading price (Code de la consommation).
- Out of stock → show "Rupture — être prévenu" linked to the existing stock-alert form, never hide the card silently or show a fake count.
- CTA goes to the product page (or adds to cart) with UTM: `?utm_source=guide&utm_medium=content&utm_campaign=<article-slug>&utm_content=<product-id>`. Strip UTMs from the canonical URL.
- If a promo or kit price is shown, it must be the price the API will charge (check `api/checkout.mjs`; see promo-codes and bundles-cross-sell).
- Novalyx cards repeat the RUO line ("For research use only — not for human or veterinary use") as on product pages.

## Step 4 — Make articles indexable
- One URL per article and per language (e.g. `/guides/<slug>`, `/en/guides/<slug>`), added to the prerender route list so `scripts/prerender.mjs` outputs real HTML, and to the sitemap.
- Unique `<title>` and meta description, one H1, hreflang between language versions (site-architecture).
- JSON-LD `Article` (headline, author, datePublished, dateModified, image) and `BreadcrumbList`; `FAQPage` only for real visible Q&As. Don't repeat full `Product` markup on articles (schema-markup).
- Internal links: product page → related guide, guide → product, a "Guides" entry in the footer or menu.

## Step 5 — Measure
- With consent only (CNIL, see analytics-tracking/rgpd-shop): GA4 report filtered on `utm_source=guide`, per `utm_campaign` (article) and `utm_content` (product).
- Without analytics consent: count orders where the cart came from a guide link via a first-party, non-identifying flag on the order (e.g. `src=guide-<slug>` stored in the order note), no cookie.
- Review monthly: visits, clicks on cards, orders, revenue per article. Update the 3 best, rework or drop articles with traffic but no clicks.

## Pitfalls
| Problem | Fix |
|---|---|
| Price in the article differs from the cart | Card reads live data; no price in prose |
| Article ranks but nobody clicks a card | Move the first card higher, make it the obvious next step |
| Same text in 4 languages machine-translated | Have each language read once; keep product names and legal lines exact |
| An article drifts into health or dosing advice | Rewrite or remove; for Novalyx it can endanger the whole shop and payment accounts |
| Thin "best X" pages copied on many slugs | One solid guide beats 20 thin ones (programmatic-seo rules) |
