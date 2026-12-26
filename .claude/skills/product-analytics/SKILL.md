---
name: product-analytics
description: Use when deciding which Novalyx, Aqualyx or Glykéa products to push, reorder, discount, bundle or drop: units and margin per product, sell-through, days of stock left, slow and dead stock (with lots and expiry dates), product-page funnel (views → add to cart → purchase), refund rate, "Me prévenir" demand for upcoming products, and a short weekly catalog health report readable on a phone.
---

<!-- Adapted from "product-analytics" in finsilabs/awesome-ecommerce-skills (MIT licence, https://github.com/finsilabs/awesome-ecommerce-skills).
Rewritten for a small catalog sold through a custom React/Vite shop on Vercel (Stripe Checkout, BTCPay, stock in api/stock.mjs, "Me prévenir" emails via /api/alert) instead of Shopify/WooCommerce apps (Inventory Planner, Metorik, Glew, Hotjar removed). Fashion benchmarks replaced by consumable/lot-based rules; markdown table rewritten to respect expiry dates, the French 30-day reference price and honest urgency. Works standalone. -->

# Product analytics for a small shop

Goal: every week, know in 2 minutes which products earn money, which are about to run out, which sleep on the shelf, and which product pages lose visitors. With a catalog of a few dozen variants, a spreadsheet beats any app.

## Brand limits (always)
- **Novalyx**: research use only. A product "not selling" is never fixed with use, effect or dosing wording, before/after angles or human-use hints.
- **Glykéa**: no health or blood-sugar claims to boost a slow product.
- **Aqualyx**: lab waters described by spec (sterility, volume, preservative), no medical use.
- No fake scarcity ("plus que 2 !" when untrue), no invented strikethrough price.

## Step 1 — Gather the data (once a week, from the phone)
| Source | What to export | Where |
|---|---|---|
| Stripe | Payments of the last 30/90 days with metadata (order id, lines) | Dashboard → Payments → Export, or the order emails from api/notify.mjs |
| BTCPay | Settled invoices with order id | BTCPay → Invoices → Export CSV |
| Bank transfer (if TRANSFER_ON) | Orders marked paid | Order emails / bank app |
| Stock | Units on hand per product and size, lot number, expiry date | His own stock sheet; on the site, `AVAILABLE`, `STOCK_SIZES`, `PREORDER_OPEN` in src/App.jsx and api/stock.mjs |
| Refunds / returns | Refunded orders and reason | Stripe → Refunds; returns log (see `returns-management`) |
| Product-page funnel | `view_item`, `add_to_cart`, `begin_checkout`, `purchase` per item | GA4 → Explore → Funnel, breakdown `item_name` (needs `analytics-tracking`; only consenting visitors are counted, so read rates, not absolute numbers) |
| Demand for upcoming products | Count of "Me prévenir" emails per product | /api/alert messages (label per product) |

Ask the user for the exports he can get; if he can only paste order emails, parse those. Count only paid orders (Stripe succeeded, BTCPay Settled).

## Step 2 — Compute per product and size
- **Units sold** and **revenue** over 30 and 90 days.
- **Contribution margin** per unit: price − landed cost − payment fee − packaging/shipping share (method in `profit-margin-analysis`).
- **Sell-through** = units sold ÷ (units sold + units on hand) since the lot arrived. Over 70 % in 60 days: healthy. Under 30 % after 60 days: slow.
- **Days of stock left** = units on hand ÷ average daily sales (last 30 days). No sale in 30 days → write "aucune vente récente", not a number. Compare with the supplier lead time + analysis time (see `demand-forecasting`): if days left < lead time + 14, flag "à recommander".
- **Days to expiry** of the oldest lot (FEFO: oldest lot ships first).
- **Refund/return rate** = refunded units ÷ units sold. Over 5 % on one product: look at the reason before reordering.
- **Page funnel**: view → add to cart (typical 5–15 %, under 3 % = page problem), add to cart → purchase (typical 40–60 %, low = checkout or shipping cost issue, see `checkout-optimization`).
- Exclude products launched less than 30 days ago from "slow" flags.

## Step 3 — Classify and act
| Situation | Action |
|---|---|
| High margin, good sell-through | Push: homepage position, TikTok/email for Aqualyx and Glykéa, bundles (`bundles-cross-sell`), check stock covers lead time |
| Many views, low add to cart | Fix the page: real photos (`product-images`), clear spec and price per unit, lot/COA link for Novalyx, shipping cost shown early, FAQ answering objections (`cro`, `copywriting`) |
| Good add to cart, few purchases | Checkout or shipping-cost problem, not product problem |
| Slow (sell-through < 30 % at 60 days), expiry far | Bundle with a fast seller, feature it, offer to B2B buyers (`b2b-wholesale`); a discount only if honest (see below) |
| Slow and expiry within ~4 months | Decide early: honest clearance price, B2B lot offer, or stop reordering. Never sell past expiry; state the expiry date on the page if it is short |
| Low margin and slow | Candidate to drop or reprice (`pricing`) |
| Many "Me prévenir" on an upcoming product | Evidence to order it first; email the list when it arrives (consent already given) |
| High refund rate | Check the reason (breakage, wrong expectation, supplier lot) before any reorder |

**Honest discounts**: the "was" price shown must be the lowest price of the last 30 days (Code de la consommation L112-1-1, see `promo-codes`); no countdown or "dernières unités" unless true; keep prices identical in src/App.jsx and api/checkout.mjs.

## Step 4 — Weekly catalog health report (French, phone-sized)
```
SANTÉ DU CATALOGUE — semaine du [date] — [marque]
Chiffres clés : X commandes payées · CA X € · marge X € · X références actives
À recommander (stock < délai fournisseur + 14 j) : [produit taille] — X j de stock
Meilleures ventes (30 j) : [produit] X unités · marge X €/u · X j de stock
Dorment (> 60 j, écoulement < 30 %) : [produit] X unités · X € immobilisés au coût · péremption [date] → action proposée
Pages qui perdent : [produit] X vues, X % ajout panier → piste
Demande à venir : [produit] X « Me prévenir »
Retours/remboursements : [produit] X % → raison
Décisions à prendre : 1–3 lignes
```
Always show stock value at cost for slow products (cash tied up matters more than units), and keep each line actionable.

## Pitfalls
- Counting unpaid Bitcoin invoices or abandoned Stripe sessions as sales.
- Comparing GA4 counts with orders: consent and ad blockers hide many visits, use rates.
- Treating pre-order products as zero stock "dead" items: they have no stock by design.
- Kits: count a kit sale against the stock of each item it contains (check how KIT_UNITS is used in src/App.jsx and api/checkout.mjs).
- Changing a price or stock flag in one file only: the front (src/App.jsx) and API (api/checkout.mjs, api/stock.mjs) must stay in sync (`add-product`).
