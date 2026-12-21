---
name: promo-codes
description: Use when creating, changing, ending or checking a promo code on the Novalyx, Aqualyx or Glykéa shops (welcome code, seasonal code, creator code, first-order-only code), deciding how codes stack with quantity tiers, kits or the Bitcoin discount, keeping front and API in sync, or checking a promotion against French price rules (30-day reference price) and honest urgency.
---

# Promo codes

Adapted from `coupon-management` in finsilabs/awesome-ecommerce-skills (MIT licence). Rewritten for the shop's own code-based promo system (`PROMOS`, `PROMO_END`, `FIRST_ORDER_ONLY` in a React/Vite front + Vercel `/api`), French/EU price rules and the brands' limits; Shopify/WooCommerce/database parts removed. Works standalone.

## How promo codes work in this shop
Read before touching anything:
- **`api/checkout.mjs`** (source of truth, the server charges this):
  - `PROMOS = { CODE: rate }` — e.g. `BIENVENUE10: 0.10`. The rate applies to items only, never to shipping.
  - `PROMO_END = { CODE: Date.UTC(...) }` — end time in UTC (Paris = UTC+1 in winter, UTC+2 in summer). After it, `promoOf()` returns null.
  - `FIRST_ORDER_ONLY = ["BIENVENUE10"]` — refused (HTTP 409 + `FIRST_ORDER_MSG`) if the email or the same delivery address already has a paid order (Stripe or BTCPay), checked by `alreadyCustomer()`; also enforced in `api/card.mjs`.
  - `computeOrder()`: the promo is combined with quantity tiers; the Bitcoin −5 % (`BTC_DISCOUNT`) applies **only when no promo code** is used; free-shipping threshold is computed **before** the code, so a code never makes the buyer lose free shipping.
- **`src/App.jsx`**: same `PROMOS` and `PROMO_END` (with `promoRateOf()`) for the displayed price. Any seasonal decor/banner tied to a code (e.g. `HW_END`, `HW_CODE`) must use the same end date.
- Codes are case-insensitive and trimmed (`trim().toUpperCase()`).

## Step 1 — Decide the promotion before coding
Answer in writing:
1. **Why** (welcome, reactivation, season, creator/partner, B2B)? Which brand?
2. **Rate** and **margin check** with `profit-margin-analysis`: after the tier discount + code + Stripe fees + shipping, is the order still profitable? 10 % is the default; above 15 % only with a reason.
3. **Who** can use it: everyone, first order only (`FIRST_ORDER_ONLY`), one creator's audience (one code per creator so `attribution` can count it).
4. **Start and end** date/time in Paris time → convert to UTC for `PROMO_END`.
5. **Stacking**: today a code combines with quantity tiers and replaces the Bitcoin −5 %. Say it on the page if it matters.
6. **Exclusions** wanted (kits, wholesale)? The current system has none: if needed, it must be coded server-side in `computeOrder()`.

## Step 2 — French price rules
- **Reference price (L112-1-1 Code de la consommation, EU Omnibus)**: when you show a struck-through "before" price or "−20 %" on a product, the reference price must be the **lowest price charged in the previous 30 days**. Don't raise prices before a promotion to inflate the discount.
- A code typed at checkout with no displayed strike-through is fine, but any banner saying "−15 % sur tout" must be true for every product it covers.
- **Honest urgency**: the end date shown must be the real `PROMO_END`; after it, the code must actually stop. No countdown that restarts, no "dernier jour" repeated. Extending a promotion = announce it as a new one.
- Conditions must be stated where the code is advertised: rate, what it applies to (items, not shipping), first order only, end date.
- Creator codes: the creator must disclose the partnership ("Publicité" / "Collaboration commerciale", French influencer law 2023) — see `influencer-marketing`. Novalyx: no creator codes.
- Brand limits: no health or effect claims in promo copy (Glykéa), RUO mention kept (Novalyx), no "stock up for your cure/cycle" type wording.

## Step 3 — Implement
1. Add/change the code in **both** `api/checkout.mjs` and `src/App.jsx`: same name, same rate, same `PROMO_END`.
2. First-order only → add it to `FIRST_ORDER_ONLY` in `api/checkout.mjs` (`api/card.mjs` imports it).
3. To end a code early: remove its line from `PROMOS` in both files (or set `PROMO_END` to now). Keep a note of past codes in the commit message for accounting.
4. Never trust a discount sent by the browser: the server recalculates from `PROMOS`.
5. Bilingual messages (FR/EN, and DE/NL dictionaries if present) for "code invalide", "code expiré", "réservé à la première commande".

## Step 4 — Test
- Code in lowercase with spaces → accepted.
- Expired code (temporarily set `PROMO_END` in the past on a preview) → refused, price unchanged.
- First-order code with an email that already ordered → refused with the clear message.
- Code + quantity tier, code + Bitcoin (no extra −5 %), code + free-shipping threshold.
- Total on screen = amount on Stripe Checkout / BTCPay invoice.
- Only commit/push when the user asks.

## Step 5 — Measure and watch abuse
- Orders and revenue per code (Stripe metadata `promo`, BTCPay metadata); margin per code.
- Abuse signs: same address with many emails on `BIENVENUE10`, a code leaked on coupon sites (then end it and create a new one). See `fraud-chargebacks`.
- After the promotion, check that prices returned to normal and banners are gone.

## Output
Reply in French: the promotion summary (code, rate, who, dates in Paris time and UTC, stacking), margin check, the legal mentions to show, the exact lines to change in `api/checkout.mjs` and `src/App.jsx`, and the test list.
