---
name: fraud-chargebacks
description: Use when an order on the Novalyx, Aqualyx or Glykéa shops looks suspicious, a card payment is disputed (chargeback / litige Stripe), card testing or promo-code abuse appears, a "virement" proof looks fake, or when setting up fraud rules for the Stripe Checkout, BTCPay and bank-transfer payments.
license: MIT (adapted from finsilabs/awesome-ecommerce-skills "fraud-detection", MIT)
---

# Fraud and chargebacks for the three shops

Source: adapted from `fraud-detection` in finsilabs/awesome-ecommerce-skills (MIT). Rewritten for this repo: custom shop on Vercel, card payments through Stripe Checkout (`api/card.mjs`, webhook `api/notify.mjs`), Bitcoin through BTCPay (`api/checkout.mjs`), bank transfer (virement) confirmed by hand, no database (Stripe and BTCPay are searched by email). Shopify/WooCommerce sections and the Redis code removed; EU (PSD2/3-D Secure) and dispute handling added.

Goal: lose as little as possible to fraud **without** refusing good customers. Every blocked honest order is lost revenue too.

## Why it matters more here

A card processor judges a shop by its dispute rate. Too many disputes = higher fees, money held back, or a closed account. For a niche shop that depends on one card processor, keeping disputes very low (aim well under 0.5 % of card payments per month) protects the whole business. Never misdescribe products to the processor to stay accepted: that is a faster way to lose the account.

## Step 1 — What each payment method risks

| Method | Main risk | Rule |
|---|---|---|
| Card (Stripe Checkout) | stolen card, "friendly fraud" (customer disputes after receiving), card testing | 3-D Secure + review signals + proof of delivery |
| Bitcoin (BTCPay) | almost none after settlement; underpayment | ship only when the invoice is **Settled**; never on "Processing" for large amounts |
| Virement | fake transfer screenshot, transfer recalled | ship only when the money is **on the bank account**, never on a screenshot or "virement en cours" |

## Step 2 — Card payments: use what Stripe already gives

- 3-D Secure: in the EU, strong customer authentication is required for most card payments and Stripe Checkout handles it automatically. Authenticated payments shift the liability for "fraudulent" disputes to the bank. It does not cover "not received" or "not as described" disputes: those need evidence (Step 5).
- Radar: basic fraud scoring is included on Stripe's standard pricing; each payment shows a risk level (normal / elevated / highest) in the dashboard. Custom rules (block, review, request 3-D Secure) need the paid "Radar for Fraud Teams" add-on: check the current price in the Stripe dashboard before recommending it; at low volume, manual review is often enough.
- Check the risk level of each payment before shipping (Dashboard → Paiements → the payment → "Risque"). The webhook in `api/notify.mjs` can include `outcome.risk_level` in the seller email so it's visible on the phone: read the charge (`payment_intent` → `latest_charge` → `outcome`) with the existing secret key.

## Step 3 — Signals worth a second look (hold, don't auto-refuse)

Score each order mentally; two or more = check before shipping:
- Stripe risk "elevated" or "highest".
- Billing country ≠ shipping country ≠ IP country, or shipping to a parcel forwarder / reshipper address.
- First order, unusually large basket, express shipping, several units of the most expensive item.
- Email looks generated (random letters + numbers), name doesn't match email, phone invalid.
- Several card attempts declined before one succeeds (card testing).
- Same address or email reusing the first-order promo with variations (`FIRST_ORDER_ONLY` abuse: "jean.dupont+1@", same street with a different name).
- Customer pushes to change the shipping address after payment.

Check: reply to the order email asking a simple confirmation (e.g. confirm the delivery address and a phone number). Fraudsters rarely answer; real customers do within a day. No answer after 48 h → refund in full (a refund is cheaper than a dispute) and cancel.

FR message:
> Bonjour, merci pour votre commande [n°]. Avant l'expédition, pouvez-vous nous confirmer l'adresse de livraison et un numéro de téléphone joignable pour le transporteur ? Sans réponse sous 48 h, la commande sera annulée et intégralement remboursée. Cordialement, [marque]

## Step 4 — Card testing and bots

Signs: many small or failed payments in minutes, same card prefix, odd hours. The checkout already has a honeypot field (`body.website`). If testing appears:
- Turn on Stripe's built-in protection settings and check declined payments in the dashboard.
- Add a simple per-IP limit in the Vercel function (e.g. refuse more than N checkout attempts per IP per hour) using Vercel's edge/firewall rate limiting rather than a new database.
- Never reveal why a payment was refused in the error message ("refusé" is enough).

## Step 5 — Disputes (litiges): win them with evidence

Prevention:
- Ship with tracking; for orders above a threshold you set (e.g. 150 €), use delivery with signature.
- Use a recognisable statement descriptor (brand name) so customers don't dispute an unknown line on their statement.
- Answer customer emails fast; offer a refund before the customer goes to the bank.
- Clear CGV, product description and (Novalyx) RUO acknowledgement accepted at checkout.

When a dispute arrives (Stripe emails you; the deadline is shown in the dashboard, usually a few days to submit):
1. Don't ignore it: no answer = lost automatically.
2. If the customer is right (not delivered, wrong item), accept and refund; it's cheaper than fighting.
3. Otherwise submit in Stripe → Litiges: order email/confirmation, tracking with delivery proof matching the address, CGV accepted, product page at the time, email exchanges, 3-D Secure result, for "not received" the carrier's proof of delivery.
4. Keep the tone factual; one short summary paragraph plus files.

## Step 6 — Blocklist (and RGPD)

After a confirmed fraud (lost dispute for "fraudulent", fake transfer), note the email, shipping address and, if available, card fingerprint from Stripe in a private list (not in the public repo). Legitimate interest allows this if limited: only identifiers needed, only confirmed cases, delete after a set period (e.g. 2 years), mention fraud prevention in the privacy policy (see rgpd-shop skill). Never use it to refuse someone because of where they live or who they are.

## Step 7 — Review monthly (5 minutes)

- Number of disputes ÷ number of card payments this month.
- Refunds made after a check vs. orders shipped after a check.
- Honest customers who were held (false positives): if many, loosen the signals.

## Never

- Ship on a transfer screenshot, a "Processing" Bitcoin invoice, or before a card payment is marked succeeded.
- Refuse orders based on name, origin or nationality.
- Store full card numbers anywhere (Stripe keeps them; you never need them).
- Lie to the processor about products or to a bank in a dispute.
- Add paid fraud tools before the numbers justify them.
