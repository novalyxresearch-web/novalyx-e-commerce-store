---
name: google-shopping-feed
description: Use when putting Aqualyx or Glykéa products on Google Shopping / Merchant Center (free listings or Shopping ads), building or fixing the product feed from the shop's own data, fixing disapprovals (price mismatch, missing GTIN, policy), or asking whether a product is even allowed on Google. Novalyx is excluded.
---

# Google Shopping feed (Merchant Center)

Adapted from `google-shopping-feed` in finsilabs/awesome-ecommerce-skills (MIT licence). Rewritten for the founder's own sites (custom React/Vite shop on Vercel for Novalyx; static HTML sites for Aqualyx and Glykéa) instead of Shopify/WooCommerce apps; French market (EUR, French language), Google policy check first, honest data only. Works standalone.

## Step 0 — Is this product allowed? (always first)
- **Novalyx (research peptides): excluded.** Google Merchant Center policies on unapproved pharmaceuticals and supplements block these substances whatever the "research use only" wording. Do not create a feed, a free listing or an ad for Novalyx, and do not try to rename products to pass review.
- **Aqualyx (bacteriostatic / lab waters)**: check the current Google Shopping "Healthcare and medicines" and "Dangerous products" policies for France before building anything. Bacteriostatic water can be read as an injectable/pharmaceutical product; if Google classes it that way, list only plain lab waters or skip. Product texts must say laboratory use, no injection or human-use wording.
- **Glykéa (syringes, alcohol wipes, CGM sensor patches, cooling pouches)**: check the same healthcare policy for medical devices in France. Wipes, patches and cooling pouches are usually fine; syringes may be restricted or need extra checks. No health claims in titles or descriptions ("contrôle la glycémie", "soigne").
- Write down the decision per product with the date and the policy page read. If unsure, start with the clearly allowed products only.

## Step 1 — Merchant Center account
1. Create the account (merchants.google.com) per brand/domain, business info, return policy and shipping settings matching the site's terms (CGV) — same delays, same prices, same 14-day withdrawal right.
2. Verify and claim the domain (meta tag in `index.html` or DNS).
3. Free listings first; link Google Ads only when `paid-ads` says ads are allowed and worth it.

## Step 2 — Build the feed from the shop's real data
There is no Shopify app here; the feed is a file the site serves.
- **Aqualyx / Glykéa static sites**: create `feed.xml` (RSS 2.0, `xmlns:g="http://base.google.com/ns/1.0"`) next to `index.html`, or a Google Sheet feed if the founder prefers editing on his phone. Data comes from the products shown on the page (name, price, image, availability) — copy it exactly.
- One `<item>` per sellable variant:
  - `g:id` stable and unique (e.g. `GLY-SYR-100`), never reused.
  - `g:title` ≤ 150 chars, important words first: brand + product + key attribute + quantity (e.g. "Glykéa lingettes alcoolisées 70 % – boîte de 100").
  - `g:description` factual, French, no health claims, no comparison with competitors.
  - `g:link` = the exact page where that product and price are shown; `g:image_link` = real product photo (≥ 800×800 px, no added text or logo overlay, no watermark; see `product-images`).
  - `g:price` with currency, e.g. `9.90 EUR`, exactly the price on the page incl. TVA.
  - `g:availability` = `in_stock`, `out_of_stock` or `preorder` (+ `g:availability_date`) — must match the page.
  - `g:condition` `new`, `g:brand` (Aqualyx Lab Solutions / Glykéa), `g:google_product_category` (Google taxonomy id), `g:item_group_id` for variants of the same product, `g:shipping` if not set in account settings.
- **Identifiers**: give a `g:gtin` only if the product really has an EAN barcode from GS1 (own brand) or the manufacturer. Never invent or borrow a GTIN. For own-brand products without EAN: `g:identifier_exists` = `no` plus `g:brand` and `g:mpn` (your own reference).
- **Sale prices**: `g:sale_price` only for a real promotion with start/end dates (`g:sale_price_effective_date`). The normal `g:price` must be the real usual price (in France, the reference price for an announced reduction is the lowest price of the last 30 days, Code de la consommation L112-1-1). No fake "before" price.
- Add matching JSON-LD `Product`/`Offer` on the page so Google sees the same price and availability (`schema-markup`).

## Step 3 — Submit and check
1. Merchant Center → Products → Feeds → add primary feed → scheduled fetch of `https://<domain>/feed.xml` (daily).
2. After the first fetch: Diagnostics → fix every error; warnings next.
3. Each time a price, stock or product changes on the site, update the feed the same day (price mismatch = disapproval and possible account warning).

## Common disapprovals
| Reason | Fix |
|---|---|
| Price or availability mismatch | Same number on page, JSON-LD and feed; update all three together |
| Missing identifier | Real EAN if it exists, else `identifier_exists=no` + brand + mpn |
| Image problem | Real photo on clean background, no promo text, ≥ 800 px |
| Landing page error | URL must return 200, open on phone, show the product and the add-to-cart |
| Healthcare / unapproved product policy | Remove the product from the feed; do not reword to get around it |
| Misrepresentation | Complete legal pages (mentions légales, CGV, contact, returns), real company details, no exaggerated claims |

## Output
Reply in French: the policy decision per product (allowed / not / to check, with the policy read), the feed file or sheet ready to publish, where to put it on the site, the Merchant Center steps on a phone, and what to check after the first fetch. Do not commit or publish without the founder asking.
