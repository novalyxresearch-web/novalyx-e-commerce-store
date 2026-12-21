---
name: bundles-cross-sell
description: Use when raising average order value on the Novalyx, Aqualyx or Glykéa shops with kits, packs, quantity tiers, "souvent acheté avec" suggestions, cart add-ons or post-purchase offers: which pairs to suggest, where to show them, honest bundle pricing, keeping front and API prices and stock in sync, measuring the lift.
---

# Bundles, kits & cross-sell

Adapted from `cross-sell-upsell-engine` and `product-bundles-kits` in finsilabs/awesome-ecommerce-skills (MIT licence). Rewritten for a custom React/Vite shop on Vercel with its own `/api` functions (no Shopify/WooCommerce apps), French/EU pricing rules and the three brands' legal limits. Works standalone.

## Goal
Sell more per order to people who are already buying, without hurting conversion and without misleading anyone. Start with ONE placement, measure, then add the next.

## Step 1 — Know what the shop already does
Before proposing anything, read the shop code (`src/App.jsx`, `api/checkout.mjs`, `api/stock.mjs`) and list what exists. In the Novalyx shop, look for:
- **Kits** (e.g. `kit-glp3rt`) and `KIT_UNITS` — how many units of each component a kit takes from stock. Must be identical in `src/App.jsx` and `api/stock.mjs`.
- **Packs / quantity tiers**: `TIER_TOTALS`, `baseDisc`, `lineTotal`, `isPackSize`, and the per-pack Stripe links.
- **Cross-sell flag**: `XSELL_BAC` ("Souvent acheté avec : eau bactériostatique"), only on when the whole cart is paid in one go (not with one-product Stripe links).
- **Prices on the server**: `PRICES` in `api/checkout.mjs`. The server always recalculates the total; the front-end price is display only.
- **Promo codes**: `PROMOS` / `PROMO_END` (front and API must match), and how promos stack with tier discounts.
Summarise in 5 lines what exists before suggesting changes.

## Step 2 — Pick pairs that make sense for the buyer
Good pairs are things the buyer will need anyway, used together, bought at the same rhythm.

| Brand | Natural pairs / kits | Never |
|---|---|---|
| **Glykéa** (diabetes daily-care supplies) | syringes + alcohol wipes; CGM sensor patches + wipes; cooling pouch + travel kit; "1-month" or "3-month" supply packs | No health claims ("améliore la glycémie"), no dose or insulin advice, no suggestion based on a condition the shopper typed |
| **Aqualyx** (bacteriostatic & lab waters) | waters in several volumes; water + sterile lab consumables; multi-packs for labs | No injection or human-use wording |
| **Novalyx** (research peptides, RUO) | a peptide + laboratory water as a **research kit**; same molecule in a larger pack | No dosage, protocol, "stack", "cycle", body-result or human-use wording in the suggestion; keep "Pour la recherche uniquement / Research use only" visible on kit pages |

Rules:
- 1 to 3 suggestions max per placement; never suggest the product already in the cart or an out-of-stock / pre-order item unless clearly labelled.
- New products have no sales history: pair them by hand with a best-seller.
- Below ~1,000 orders, hand-picked pairs beat any "algorithm". If he wants data, count co-purchases from an order export (pairs bought together ≥ 3 times).

## Step 3 — Choose the placement (one at a time)
| Placement | Lift | Risk to conversion | Order |
|---|---|---|---|
| Product page, under the buy button ("Souvent acheté avec") | medium | low | 1st |
| Cart / panier (1–2 add-ons, one tap to add) | high | low | 2nd |
| Order confirmation page or confirmation email (reorder pack, complementary item) | medium | none (already paid) | 3rd |
| Checkout / payment step | high | medium–high | last, only with an A/B test |

Phone first: the add-on must fit on one mobile screen with a clear "Ajouter" button and the price visible. No pre-ticked boxes: adding something must always be an active choice by the buyer (EU Consumer Rights Directive art. 22 / Code de la consommation L121-17).

## Step 4 — Price bundles honestly
- Show the real comparison: "Séparément : 74,98 € · Kit : 62,99 € · vous économisez 11,99 €". The "séparément" price must be the sum of the current normal prices.
- A struck-through "before" price on a promotion must be the lowest price of the last 30 days (Code de la consommation L112-1-1). A permanent kit price compared with the sum of separate prices is fine as long as the separate prices are real.
- Typical discount: 5–15 % for a kit, tiers like 2 = −10 %, 3 = −15 %, 5+ = −20 %. Check the margin with `profit-margin-analysis` before going deeper (shipping and payment fees eat small orders).
- Decide and write down whether promo codes stack with kit/tier discounts. Test the combination on the server.
- No fake urgency ("plus que 2 kits !") unless it is the real stock number coming from `/api/stock`.

## Step 5 — Implement safely in this codebase
1. Add/change the product or tier in `src/App.jsx` **and** the same price in `api/checkout.mjs` (`PRICES`, tiers). Never trust a price sent by the browser.
2. A kit must decrement each component: update `KIT_UNITS` in both `src/App.jsx` and `api/stock.mjs`; a kit is buyable only if every component is in stock.
3. If payment uses one-product Stripe links, a cart add-on cannot be paid together: keep the cross-sell off or create a dedicated Stripe link for the kit.
4. Keep the bilingual texts (FR/EN) and the RUO / no-health-claim wording.
5. Test: add the kit, check total on screen = total charged by the API; order 1 test kit and check each component's stock went down; try the case where one component has only 1 unit left.
6. Only commit/push when the user asks.

## Step 6 — Measure
Weekly, from orders (not from impressions alone):
- % of orders containing a suggested item or a kit (attach rate) — aim 5–15 %.
- Average order value of orders with vs without kit/add-on.
- Conversion rate of the product page before/after (if it drops, remove or move the suggestion).
Use `ab-testing` if traffic allows; with low traffic, compare 2–4 week periods and say the result is indicative.

## Common mistakes
| Problem | Fix |
|---|---|
| Front shows one price, API charges another | Same table in `App.jsx` and `api/checkout.mjs`; server recalculates |
| Kit sold but component stock not reduced | `KIT_UNITS` identical in front and `api/stock.mjs`; test with an order |
| Too many suggestions, buyer hesitates | Max 3, most relevant first |
| Suggested item out of stock | Filter with `inStock()` / `orderable()` |
| Suggestion copy drifts into health or usage claims | Run `copy-editing` with brand limits before publishing |

## Output
Reply in French. Give: what exists today, the 1–3 pairs/kits to add with prices and margin check, the placement to start with, the exact files and constants to change, and how to measure it in 2–4 weeks.
