---
name: bot-protection
description: Use when bots hit the Novalyx, Aqualyx or Glykéa shops (React/Vite + /api functions on Vercel): spam on contact, stock-alert or newsletter forms, card testing on the payment API, scraping of prices, fake orders, traffic spikes from one source, or before opening a form or API endpoint to the public. Rate limits, honeypots, invisible challenge, origin checks, monitoring.
---

# Bot protection for the shops

Adapted from `bot-protection` in finsilabs/awesome-ecommerce-skills (MIT licence). Rewritten for a custom shop on Vercel (`api/*.mjs` serverless functions, Stripe, BTCPay, SMTP mail) instead of Shopify/WooCommerce apps; sneaker-drop and waiting-room parts removed; CNIL notes added. Works standalone. Pairs with `fraud-chargebacks` (what to do once a suspicious order exists) and `rgpd-shop` (consent for any new third-party script).

## Threats that matter here
1. **Card testing**: bots call the payment endpoint (e.g. `api/card.mjs`, `api/checkout.mjs`) with stolen cards in small amounts → Stripe fees, disputes, account risk.
2. **Form and email spam**: endpoints that send mail (`api/notify.mjs`, `api/alert.mjs`, contact or "prévenez-moi" forms) abused to flood the mailbox or send mail to third parties → domain reputation damage.
3. **Fake orders / promo abuse**: scripted orders with first-order codes, unpaid bank-transfer orders that block stock.
4. **Scraping**: competitors copying prices and texts. Usually low harm; don't hurt real shoppers to stop it.

## Step 1 — Inventory the public surface
Read `api/` and list every endpoint with: method, what it triggers (payment, email, stock read, external call), whether it needs a secret, and who should call it (the shop page only, a cron, BTCPay/Stripe webhook). Webhooks must verify their signature (Stripe `Stripe-Signature`, BTCPay `BTCPay-Sig`); crons must check `CRON_SECRET` (Vercel sends `Authorization: Bearer <CRON_SECRET>`). Flag any endpoint that sends email or creates a payment without any check.

## Step 2 — Cheap defences first (no new service)
In order of value:
1. **Validate input strictly on the server**: allowed product ids/sizes only, quantity bounds, email format, max text length, country/zone from a fixed list. Reject everything else with 400.
2. **Never let a request choose the email recipient** other than the shop's own address (or the buyer's own confirmed email for an order).
3. **Honeypot field** on every public form: a hidden input (e.g. `website`) that humans leave empty; if filled, return 200 and do nothing.
4. **Minimum fill time**: embed the page-load timestamp; reject submissions faster than ~3 seconds.
5. **Origin check** on browser-only endpoints: accept only `Origin`/`Referer` of the shop domains (novalyxresearch.com, aqualyxlab.com, the Glykéa domain, plus the Vercel preview domain if needed). Not a security wall, but it stops lazy bots.
6. **Basic rate limit per IP** (`x-forwarded-for`, first value): e.g. payment creation 5/min and 20/hour, forms 3/min. In serverless memory a counter only lives per instance, so treat it as a first filter; for a reliable limit use Vercel Firewall rate-limiting rules (dashboard → Firewall → custom rule on the path) or a small key-value store — ask before adding any new service or paid plan.
7. **Stripe side**: keep Radar on, require 3-D Secure where offered, and set a minimum order amount so 0.50 € card tests fail. Create PaymentIntents only after server-side price calculation.

## Step 3 — Invisible challenge for risky actions (optional)
If spam or card testing continues, add an invisible challenge on payment and form submits only, never on browsing:
- **Cloudflare Turnstile** (free, mostly invisible). Front: `<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>` + `<div class="cf-turnstile" data-sitekey="...">`. Server: POST the token to `https://challenges.cloudflare.com/turnstile/v0/siteverify` with the secret from an environment variable; refuse if `success` is not true.
- Put the secret in Vercel environment variables, never in `src/`.
- CNIL: a challenge used only for security can run without consent, but list it in the privacy policy (processor, purpose "sécurité / lutte anti-spam"). Avoid Google reCAPTCHA unless consent is handled, as its data use goes beyond security.
- Test on phone: a challenge that blocks real buyers costs more than the bots.

## Step 4 — Watch and react
- Weekly: Stripe dashboard → failed payments and Radar blocks; mailbox spam volume; Vercel logs/analytics for spikes on one endpoint or one IP range.
- Signs of card testing: many failed small payments within minutes, different cards, same IP or same email pattern → tighten the payment limit, enable Turnstile on payment, contact Stripe if it continues.
- Keep logs minimal (IP + time + endpoint + result), delete them after a short period (e.g. 30 days) per `rgpd-shop`.

## Don'ts
- No blocking whole countries where real customers live; no CAPTCHA on every page.
- No phone-number or ID verification for ordinary purchases (disproportionate under GDPR).
- No fake "high demand / queue" pages to create urgency.
- Don't commit, push or add a paid service without the user asking.

## Output
Reply in French: the list of public endpoints with risk level, the 3–5 fixes to do first (with file and line), code for the chosen fixes, how to test them (including on a phone), and what to watch next week.
