---
name: checkout-optimization
description: Use when the cart or payment step of the Novalyx, Aqualyx or Glykéa shops loses buyers, or before changing the checkout: card via Stripe, Bitcoin via BTCPay (Revolut/Kraken/Coinbase), bank transfer (virement), shipping cost shown early, form fields, mobile flow, trust signals, French L221-14 order-button rules, honest urgency only, measuring abandonment.
---

# Checkout optimization

Adapted from `checkout-flow-optimization` in finsilabs/awesome-ecommerce-skills (MIT licence). Rewritten for a custom React/Vite shop on Vercel with its own `/api` functions (no Shopify/WooCommerce apps), the shop's real payment methods (Stripe, BTCPay, virement), French/EU consumer law and the three brands' legal limits. Works standalone.

## Goal
Fewer people giving up between "Ajouter au panier" and "paiement reçu", without dark patterns and without breaking legal mentions. Change one thing at a time and measure.

## Step 1 — Map the real checkout first
Read `src/App.jsx` (cart, payment buttons, checkboxes, FAQ "Comment payer") and `api/checkout.mjs`, `api/card.mjs`, `api/btcpay.mjs`. Write down in 5–8 lines:
- **Payment switches** in `CONFIG`: `CARD_ON` (Stripe Checkout: Visa, Mastercard, Apple Pay, Google Pay), `BTC_ON` (BTCPay invoice valid 60 min, `BTC_DISCOUNT` −5 % when no promo code), `TRANSFER_ON` (virement: IBAN + reference by email, order reserved 48 h). Note which are on.
- **Server total**: `computeOrder()` in `api/checkout.mjs` recalculates prices, quantity tiers, promo, shipping (`ZONE_RATE` per zone, `BAC_ONLY_FR`, `FREE_SHIP_MIN`). The browser total is display only; both must always match.
- **Required checkboxes** (age 18+, professional/research-only use for Novalyx, CGV + privacy policy) and what is stored (`acks`).
- Steps count on a phone from cart to payment, and every field asked.
- Where shipping cost first appears.

## Step 2 — Find where people drop
Before redesigning, get numbers (see `analytics-tracking` / `conversion-tracking`):
- `begin_checkout` → `purchase` rate, split by payment method and by phone/desktop.
- Stripe dashboard: Checkout sessions created vs completed; declined / 3-D Secure failures.
- BTCPay: invoices created vs `Settled`, expired invoices (buyer didn't manage the Bitcoin payment).
- Virement: orders created vs money actually received within 48 h.
- Small shop = small numbers: compare 2–4 week periods and call it indicative.

## Step 3 — Fixes in order of impact
1. **Show the full price early**: shipping per zone visible in the cart (zone selector before the payment buttons), not discovered on Stripe. Total on the button = total charged ("Payer par carte — 62,99 €").
2. **Fewest fields possible**: email first (allows a cart reminder later, with consent per `emails`/`rgpd-shop`), then address. No account creation required. No phone number unless the carrier needs it; say why if asked.
3. **Payment choice made easy on a phone**: card first for most buyers (Apple Pay / Google Pay via Stripe = two taps). Bitcoin: link to the "Payer en Bitcoin" page, say the invoice lasts 60 minutes and that Revolut may deduct fees. Virement: say clearly that the order ships only once the money is credited.
4. **Clear errors**: validate each field when the buyer leaves it, in plain French; never empty the cart on an error. Promo code errors explain why (expired, first order only).
5. **Trust near the button**: "Paiement sécurisé par Stripe — nous ne voyons jamais vos données de carte", delivery time, link to CGV/returns, contact email. For Novalyx: batch COA (Janoshik) and "Pour la recherche en laboratoire uniquement".
6. **Order summary always visible**: product, format, quantity, discount, shipping, total.
7. **Mobile**: one column, big tap targets, keyboard type matching the field (`type="email"`, `inputmode="numeric"` for postcode), nothing hidden behind the sticky bar.

## Step 4 — French / EU legal rules (do not optimize these away)
- **Order button** (Code de la consommation **L221-14**): the button that commits the buyer must say clearly that the order implies payment, e.g. "Commande avec obligation de paiement" or an unambiguous "Payer 62,99 €". Before it, the buyer must see the essential characteristics, total price incl. taxes and shipping, delivery time, and withdrawal right information.
- **No pre-ticked boxes** for anything that costs extra (L121-17): insurance, add-ons, newsletter opt-in must be an active choice. The CGV checkbox must start unticked.
- **Right of withdrawal**: 14 days (L221-18), with the L221-28 5° exception for unsealed vials / sterile items stated in the CGV. Checkout texts (FAQ, chatbot) must not say a shorter period.
- **Order confirmation** on a durable medium (email) with the CGV and order recap.
- **Strong customer authentication** (PSD2): let Stripe run 3-D Secure; don't try to bypass it.
- **Brand limits**: Novalyx checkboxes (18+, professional research use, not for human consumption) stay; no health or usage wording anywhere in the checkout for Novalyx or Glykéa.

## Step 5 — Honest urgency only
Allowed: the real BTCPay invoice timer, real stock from `/api/stock`, a real promo end date from `PROMO_END`. Not allowed: fake countdowns that restart, "12 personnes regardent ce produit", "réservé pour vous 10 min" when nothing is reserved, confirmshaming ("Non merci, je préfère payer plus cher"). These are unfair commercial practices (L121-1 et seq., EU DSA art. 25 on dark patterns).

## Step 6 — Implement safely
1. Change display text in `src/App.jsx` in all languages present (FR/EN, plus DE/NL dictionaries if the string is translated there).
2. Any price, shipping or discount rule change goes in **both** `src/App.jsx` and `api/checkout.mjs` (`PRICES`, `ZONE_RATE`, `BTC_DISCOUNT`, `PROMOS`…); the server stays the source of truth.
3. Test on a phone: each payment method, each zone, with and without promo code, error cases; check screen total = Stripe/BTCPay amount. Use `webapp-testing` for a full click-through. Never make a real payment to test without the user's OK (use Stripe test mode or the smallest real amount he approves).
4. Only commit/push when the user asks.

## Output
Reply in French: what the checkout looks like today (methods on, steps, fields), where people drop (with numbers or "pas de données"), the 3 fixes to do first with the exact file and text to change, the legal points to keep, and how to measure the result in 2–4 weeks.
