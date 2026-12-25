---
name: shop-monitoring
description: Use when the founder wants to know quickly if the Novalyx, Aqualyx or Glykéa shop (React/Vite + /api functions on Vercel) is broken or losing sales: site down, card or Bitcoin payment failing, order emails not arriving, a deploy that broke checkout, sudden drop in orders, spike in failed payments or disputes. Sets up free alerts (Stripe, BTCPay, Vercel, uptime check), a 2-minute daily phone check, a monthly synthetic test order and an incident routine. No paid monitoring stack.
---

<!-- Adapted from "monitoring-alerting-commerce" in finsilabs/awesome-ecommerce-skills (MIT licence, https://github.com/finsilabs/awesome-ecommerce-skills).
Rewritten for a solo founder on a phone with a custom shop on Vercel (Stripe Checkout via api/card.mjs, BTCPay via api/checkout.mjs, Stripe webhook → api/notify.mjs, stock via api/stock.mjs, SMTP mail) instead of Shopify/WooCommerce apps or an OpenTelemetry/Prometheus/Grafana stack; SLO thresholds scaled to small-shop volume. Works standalone. -->

# Shop monitoring for a small shop on Vercel

Principle: alert on **symptoms that cost money** (no orders, payments failing, site down, order email missing), not on technical details. A handful of alerts that reach the phone beat a dashboard nobody opens. Everything below is free and set up from a phone browser.

Pairs with: `webapp-testing` (full click-through test), `secure-checkout` (security headers, 2FA), `bot-protection` (traffic spikes, card testing), `fraud-chargebacks` (disputes), `analytics-tracking` (funnel).

## 1. What can break, and where it shows

| Symptom | Likely cause in this shop | Where to see it |
|---|---|---|
| Site unreachable / blank page | Failed Vercel build, domain/DNS, JS error after deploy | Uptime check, Vercel → Deployments |
| "Paiement non configuré" / 503 from `/api/card` or `/api/checkout` | Missing or rotated env var (`STRIPE_SECRET_KEY`, `BTCPAY_*`) | Vercel → Logs (filter `/api/`) |
| 409 / "produit inconnu" at checkout | Price, size or promo out of sync between `src/App.jsx` and `api/checkout.mjs` | Vercel logs; `add-product` / `promo-codes` checklists |
| Customer paid but no order email | Stripe webhook to `/api/notify` failing, SMTP password changed, mail in spam | Stripe → Developers → Webhooks (failed deliveries); Vercel logs |
| Many failed card payments | Card testing by bots, Stripe Radar blocks, 3DS issues | Stripe → Payments (filter Failed), decline codes |
| BTC invoices created, none settled | BTCPay server down, wallet/node issue | BTCPay → Invoices, server status |
| Stock shows wrong / product not orderable | `START_STOCK`/`MANUAL_SOLD` in `api/stock.mjs` not updated, `/api/stock` error | Open `/api/stock` in the browser (JSON `left`) |
| Orders drop to zero for days | Any of the above, or traffic loss (ad paused, TikTok, SEO) | Daily check (§3) |

## 2. Free alerts to switch on once

1. **Uptime check** (e.g. UptimeRobot or Better Stack free plan; account only, nothing installed in the repo): monitor the homepage, one product page and `https://<site>/api/stock` (expects HTTP 200 and the word `left`). 5-minute interval, alert by email + their phone app. Add each brand's domain.
2. **Vercel:** Settings → Notifications → enable email/push for **failed deployments** and **usage limits**. After every push, the deployment must be "Ready"; a red build means the live site still runs the previous version (no customer impact) but the fix is not live.
3. **Stripe:** Settings → Team and security → Communication preferences: enable emails for **disputes**, **failed webhook deliveries**, **payouts failed** and Radar **early fraud warnings**. In the mobile app, turn on push for successful payments: the sound of each sale is also the best "it works" signal.
4. **BTCPay:** Store → Settings → Notifications (email) for invoices settled and invalid/expired; server admin: email if the node/wallet is not synced.
5. **Order mailbox:** a mail rule that stars order emails from the shop so a missing one is noticed; check spam weekly.

Keep it to these. If one alert fires often for nothing, raise its threshold or remove it; noisy alerts get ignored.

## 3. Daily 2-minute phone check

- Stripe app: payments today vs a normal day; any **failed** or **disputed**?
- BTCPay: invoices settled vs created.
- Order mailbox: one email per paid order (count = Stripe + BTCPay paid).
- Vercel: last deployment "Ready".
- Uptime app: all green.

Rules of thumb for a small shop (adjust once real volume is known):

| Signal | Act when |
|---|---|
| Payment success (card) | < 80 % of attempts over a day with ≥ 5 attempts, or ≥ 5 failures in an hour (card testing → `bot-protection`, `fraud-chargebacks`) |
| No order | 2× the usual longest gap between orders (e.g. 3 days if orders come every day or so) → run the test order (§4) |
| Paid order without email | Any → check webhook deliveries in Stripe and SMTP |
| Dispute | Any → respond within Stripe's deadline (`fraud-chargebacks`) |
| Site down | Any alert lasting > 10 min |

## 4. Synthetic test order (monthly, and after each checkout change)

From a phone, on the live site: home → product → add to cart → cart → each payment method up to the payment page (Stripe Checkout page opens with the right total and shipping; BTCPay invoice opens with the right amount; virement instructions show the right IBAN holder). Do not pay with a real card unless a test is really needed; if a real order is placed, refund it from Stripe and note it in `MANUAL_SOLD`/stock so the count stays right. Also open `/api/stock` and check the figures. For a deeper run with screenshots and console errors, use `webapp-testing`.

## 5. When something breaks (incident routine)

1. **Confirm** from a second network (Wi-Fi off) — is it really down?
2. **Last change?** Vercel → Deployments: if the problem started with the latest deploy, use **Promote/Instant Rollback** to the previous Ready deployment (one tap, reversible), then fix calmly.
3. **Logs:** Vercel → Logs, filter the function (`/api/card`, `/api/checkout`, `/api/notify`): the error message usually names the missing env var or the rejected item.
4. **Payments provider status:** status.stripe.com; BTCPay server reachable?
5. **Tell customers if it lasts:** a short banner or social post ("Paiement par carte momentanément indisponible, virement et Bitcoin fonctionnent"), honest and dated. Reply to anyone who wrote.
6. **Afterwards:** one line in a notes file: date, what broke, how long, cause, fix, how to catch it earlier next time (often: add one alert or one checklist line).

## 6. Optional, only if volume grows

- A tiny health route (e.g. `/api/health` returning env-var presence as true/false, never the values) for the uptime check.
- Vercel Web Analytics / Speed Insights for real-user page speed (check consent needs with `rgpd-shop` before adding any tracker).
- Log a short JSON line per checkout attempt and outcome in the API (no personal data) to compute success rates; only worth it past a few dozen orders a day.

Never: log card data, full addresses or emails in Vercel logs; expose secrets in a health route; add a monitoring script to the front end without checking consent.
