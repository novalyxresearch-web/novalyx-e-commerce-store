---
name: seasonal-campaigns
description: Use when planning or preparing a seasonal or calendar campaign for Novalyx, Aqualyx or Glykéa (soldes d'hiver/d'été, Black Friday, Noël, French Days, rentrée, fin d'exercice des labos, été/voyages for Glykéa), building the yearly marketing calendar, scheduling a dated promo code and its email/SMS/TikTok countdown, or checking a seasonal offer against French rules (soldes dates, 30-day reference price, honest urgency) and brand limits.
---

<!-- Adapted from "seasonal-campaign-automation" in finsilabs/awesome-ecommerce-skills (MIT licence, https://github.com/finsilabs/awesome-ecommerce-skills).
Rewritten for a solo founder with a custom React/Vite shop on Vercel (promo codes in src/App.jsx + api/checkout.mjs, emails by SMTP / Hostinger Reach) instead of Shopify/Klaviyo; French soldes law, 30-day reference price and the three brands' limits added; fake compare-at prices, US calendar and paid-app steps removed. Works standalone. -->

# Seasonal campaigns (FR/EU, solo founder)

Goal: never build a seasonal campaign at the last minute again. One yearly calendar, one reusable kit per event, a dated promo code that switches itself off, and an honest countdown.

Pairs with: `promo-codes` (how to add the code), `emails` and `sms-whatsapp` (messages), `social` (TikTok), `launch` (new products), `demand-forecasting` (stock before a peak), `cash-flow-forecasting` (can we afford the stock).

## 1. Brand filter first

| Brand | Seasonal events that fit | Never |
|---|---|---|
| **Novalyx** (RUO peptides, wholesale kits of 10 vials, labs only) | Fin d'exercice budgétaire des labos (Nov–Dec), rentrée universitaire (Sept–Oct), new lot arrival, B2B "devis avant le 15/12" | Gift framing, Noël/Saint-Valentin consumer angles, "nouvelle année / bonnes résolutions / été / maillot" (any weight-loss or body angle, above all for GLP-type molecules), countdowns to consumers, TikTok/Meta promos |
| **Aqualyx** (bacteriostatic & lab waters) | Rentrée labos/écoles, fin d'exercice, Black Friday pro (volume price), restock reminders | Medical or injection-use claims, consumer "self-injection" angles |
| **Glykéa** (diabetes daily-care supplies) | Été/canicule & vacances (cooling pouches, travel kit), rentrée scolaire (kit for the school bag), Noël (practical gift *for* a person living with diabetes, phrased neutrally), Black Friday, soldes | Health claims ("stabilise", "protège votre glycémie"), fear-based heat messaging, using Journée mondiale du diabète (14 Nov) for a discount push (awareness content only, no promo tie-in) |

Cooling-pouch wording stays factual: "aide à garder vos produits au frais en déplacement ; respectez les conditions de conservation indiquées sur la notice de votre traitement". No temperature or efficacy promise you cannot prove with a test.

## 2. French calendar (check each year)

| Event | When | Lead time | Notes |
|---|---|---|---|
| **Soldes d'hiver** | 2nd Wednesday of January, 8 h (moved to the 1st Wednesday if the 2nd falls after the 12th), 4 weeks | 4 weeks | 2027: probably Wed 6 Jan → verify on economie.gouv.fr |
| Saint-Valentin | 14 Feb | 3 weeks | Glykéa only, light touch |
| French Days (spring) | late March / early April | 3 weeks | Promotion, not "soldes" |
| **Soldes d'été** | last Wednesday of June, 8 h (moved to the penultimate one if the last falls after the 28th), 4 weeks | 4 weeks | 2027: probably Wed 23 June → verify |
| Été / vacances | June–August | 6 weeks | Glykéa cooling + travel; stock arrives before June |
| Rentrée | late Aug–Sept | 6 weeks | Glykéa school kit; Aqualyx/Novalyx labs restart |
| French Days (autumn) | late Sept | 3 weeks | |
| Journée mondiale du diabète | 14 Nov | — | Glykéa: awareness/education content only |
| **Black Friday → Cyber Monday** | 4th Friday of November → Monday | 6–8 weeks | Biggest promo window; overseas stock must be ordered in September |
| Noël | 1–20 Dec | 6 weeks | Last order date for delivery before 24/12 (Colissimo FR: ~19–20 Dec; EU: ~14–15 Dec; check carrier) |
| Fin d'exercice labos | Nov–mid Dec | 6 weeks | B2B quotes, Chorus Pro for public labs (see `b2b-wholesale`) |

Put the calendar in one note the founder can read on his phone; each event gets a line: date, brand, offer, code, stock needed, status.

## 3. French rules that bite

- **"Soldes" only during the two legal periods.** Outside them say "promotion", "offre", "Black Friday", "vente privée". Selling at a loss is only allowed during soldes.
- **Reduction = reference price.** Any announced price reduction ("-20 %", struck-through price) must be calculated from the **lowest price charged in the 30 days before the reduction** (Code de la consommation L112-1-1). Never invent a "prix barré" or raise the price before Black Friday to inflate the discount. A promo code that applies "-15 %" at checkout on the normal price is the simplest compliant option.
- **Honest urgency only.** A countdown must end when the offer really ends, and the code must really stop working (set `PROMO_END`). No fake stock counters, no "dernières heures" that restart, no "offre prolongée" planned in advance. Low-stock messages only from the real `STOCK_LEFT`/`/api/stock` figures.
- **Emails/SMS:** only to people who consented (or existing customers for similar products, with an easy opt-out in every message). SMS: no Sundays/public holidays, 8 h–20 h, "STOP" mention (`sms-whatsapp`).
- **Withdrawal right still applies** to promo orders (14 days, same exceptions — see `returns-management`).
- **Novalyx:** promotions shown only on the site and to verified B2B contacts; RUO wording on every message.

## 4. One event kit (reuse every year)

Prepare in this order, T = start date:

1. **T-8 to T-6 weeks:** pick the offer (one simple mechanic: `-x %` code, free shipping above a threshold, or an honest bundle — see `bundles-cross-sell`). Check margin with `profit-margin-analysis`: the offer must stay profitable after Stripe fees, shipping and ad spend. Order stock (`demand-forecasting`).
2. **T-4 weeks:** write the messages once, save them as templates (FR first, EN if needed): teaser, launch, reminder, last day. Prepare 3–5 TikTok ideas (Glykéa/Aqualyx only) shot on the phone (`social`).
3. **T-2 weeks:** add the code. In the repo, `PROMOS` and `PROMO_END` must be identical in `src/App.jsx` and `api/checkout.mjs`; `PROMO_END` is a UTC timestamp — Paris is UTC+1 in winter, UTC+2 in summer (23:59 Paris on 1 Dec 2026 = `Date.UTC(2026, 11, 1, 22, 59, 59)`). Decide stacking (BTC discount does not stack with a code; first-order-only codes via `FIRST_ORDER_ONLY`). Follow `promo-codes`.
4. **T-1 week:** test on the live site from a phone: code accepted, right total, refused after a simulated end (or check the code), banner text matches the real dates in every language. Clean the email list (remove hard bounces and people inactive for 6+ months) so deliverability holds on the big day.
5. **T-0:** send the launch email in the morning (8–10 h Paris), post on TikTok, watch the first orders (see `shop-monitoring` if present).
6. **Last day:** one "dernier jour" message only to people who opened/clicked and have **not** ordered since the launch.
7. **T+1:** remove the banner and the code line (or leave `PROMO_END` to do it), and note results.

Cadence cap per event: 3–4 emails and at most 2 SMS. More burns the list.

## 5. Message skeletons (FR)

- Teaser (T-7): « Le [date], [offre simple] sur [gamme]. Réservé aux inscrits pendant [durée réelle]. »
- Launch (T-0): « C'est parti : [offre] avec le code [CODE] jusqu'au [date et heure réelles]. [Bouton : Voir la sélection] »
- Last day: « Dernier jour : le code [CODE] s'arrête ce soir à 23 h 59 (heure de Paris). »
- Glykéa summer: « Partir en vacances avec ses fournitures : la pochette isotherme et le kit voyage Glykéa. Pensez à vérifier la notice de votre traitement pour sa conservation. »
- Novalyx B2B (email to verified lab contacts only): « Fin d'exercice : devis kits de 10 flacons valables jusqu'au [date]. Produits destinés exclusivement à la recherche en laboratoire (RUO). »

## 6. Measure (simple)

After each event, one line in the calendar note: orders and revenue during the event vs the same number of days before, average basket, code uses, unsubscribes per email (alert if > 0.5 %), margin after costs, stock left. Compare with last year's same event next time. Keep what worked, drop the rest.

## Pitfalls

| Problem | Fix |
|---|---|
| Code still works after the end | Always set `PROMO_END` in both files when adding the code |
| "-30 %" on a price that was raised last month | Use the lowest price of the last 30 days as reference, or use a plain code |
| Stock runs out on day 1 | Order 6–8 weeks before; show real low-stock only; open a waitlist ("Me prévenir") |
| Banner says one date, code another | One source: write the dates once in the calendar note, copy them everywhere, check all languages |
| Promo email to people who just bought | Exclude customers who ordered since the launch from reminders |
