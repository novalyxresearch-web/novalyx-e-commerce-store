---
name: repeat-purchase
description: Use when customers of Glykéa, Aqualyx or Novalyx don't reorder, or to plan reorder reminders timed on consumption, subscriptions (abonnement), cancellation flows that respect the French "résiliation en 3 clics" rule, failed subscription payments, or win-back of lapsed buyers.
---

# Repeat purchase, subscriptions & win-back

Adapted from coreyhaines31/marketingskills `skills/churn-prevention` (MIT licence, © Corey Haines), rewritten standalone for Novalyx Research, Aqualyx Lab Solutions and Glykéa as an e-commerce repeat-purchase skill (France/EU). SaaS churn content (MRR, seats, logins, health scores, retention-tool plugs) removed. Answer the user in French unless asked otherwise.

## 1. Context first

If a brand context doc exists (see **product-marketing**), read it. Then ask only what is missing:

- Which brand and which products are consumables (bought again and again)?
- Pack sizes, and how long one pack typically lasts for a customer (from customer answers or order history, never guessed).
- Share of customers with a 2nd order; median days between 1st and 2nd order (if the shop data allows).
- Subscriptions today? If yes: payment provider, frequency options, how cancellation works now.
- Email/SMS tool and which customers gave marketing consent.

## 2. The repeat-purchase model

For a consumables shop, "churn" is simply a customer who doesn't come back when they run out. Two levers:

| Lever | What it means | Main tools |
|---|---|---|
| **Timing** | Be there the week they run out | Consumption-based reminders, subscription, easy one-tap reorder |
| **Friction** | Make reordering faster than going elsewhere | Saved cart/"recommander" button, stored address, clear stock and delivery dates |

Plus two recovery loops: **failed subscription payments** and **win-back** of lapsed buyers.

## 3. Reorder timing based on consumption

### Compute "days of supply"

```
days of supply = units in the order ÷ units the customer uses per day (or per week)
reminder day   = days of supply − delivery time − safety margin (3–5 days)
```

Where the usage rate comes from, in order of preference:
1. The customer's own past interval (2nd order date − 1st order date) — the most honest signal.
2. What the customer told you (an optional "how many do you use per week?" question at checkout or in a post-purchase email).
3. The median interval of all customers who bought the same pack.

Never derive usage from medical or dosing assumptions, and never recommend a usage frequency. The shop sells supplies; how they are used is between the customer and their care team (Glykéa) or their research protocol (Novalyx, Aqualyx).

### By brand

- **Glykéa**: wipes, syringes/needles, CGM patches, cooling pouches. Patches follow the customer's sensor change cycle as declared by the customer; wipes and needles by their own past interval. Offer pack sizes that match a month or a quarter of the customer's declared usage. Cooling pouches are durable: no reminder; cross-sell accessories instead.
- **Aqualyx**: labs reorder by volume used per month and by budget cycles. Use past order interval; for pro accounts, a quarterly "re-stock" email with their last order pre-filled works well. Mention batch/expiry dates.
- **Novalyx**: base timing only on past order interval for the same SKU. Never reference cycles, doses, protocols or "time to restart". A plain "Réapprovisionner votre commande du [date]" with the COA link is enough.

### Reminder sequence (example)

| When | Message |
|---|---|
| Reminder day | "Il vous reste environ une semaine ?" + one-tap reorder of last basket |
| +4 days if no order | Short reminder + offer to switch to subscription (if available) |
| +14 days | Stop. Move to the win-back segment later. |

Only to customers with valid consent, or under the French soft opt-in for existing customers (similar products, opt-out offered at collection and in every message). Easy unsubscribe always.

## 4. Subscriptions (abonnement / livraison programmée)

Good fit for Glykéa consumables and some Aqualyx pro accounts. Usually not appropriate for Novalyx (RUO research purchases, payment-provider risk).

### Design
- Frequency chosen by the customer (every 4, 6, 8, 12 weeks), changeable at any time.
- Real benefit, stated in euros: e.g. free shipping or a small permanent discount. No discount that disappears after the first box without saying so up front.
- Self-service in the account: skip a delivery, change date, change quantity, pause, cancel.
- Reminder email 3–5 days before each charge, with "skip / modify" links. This prevents most surprise charges, disputes and chargebacks.
- Before ordering, show clearly: price per delivery, frequency, that it renews automatically, and how to cancel. No pre-ticked subscription box.

### Cancellation: French "résiliation en 3 clics"

Since 1 June 2023 (loi n° 2022-1158 of 16 August 2022, article L215-1-1 of the Code de la consommation, details in décret n° 2023-417 of 31 May 2023), when a consumer could subscribe online, they must be able to cancel online too. In practice:

1. A free cancellation feature, directly and easily accessible from the site/account (not buried), labelled clearly, e.g. **"Résilier votre contrat"** or "Résilier mon abonnement".
2. A short page where the customer identifies themselves and the subscription concerned.
3. A confirmation step (summary + button to confirm the cancellation).
4. An acknowledgement sent on a durable medium (email) with the cancellation date and when it takes effect.

Design rules that follow from it:
- Keep the path to cancellation short and visible. A save offer may be shown, but it must be optional, must not block or lengthen the route, and the "continue cancelling" option must stay equally visible. When in doubt, show the offer after confirmation ("If you change your mind…") rather than before.
- No phone call, chat or email required to cancel; no guilt-trip copy.
- For fixed-term contracts with tacit renewal, the professional must also inform the consumer of the right not to renew, between three months and one month before the renewal deadline (loi Chatel, L215-1). Prefer no-commitment monthly subscriptions to avoid this entirely.
- This is a summary, not legal advice: tell the user to check the current text on Légifrance or the DGCCRF guidance before going live.

### Short exit survey (optional, one question, after or beside the cancel button)

| Reason | What to do |
|---|---|
| I have too much stock | Offer skip or longer interval (optional link) |
| Too expensive | Show a larger pack with lower unit price (if it exists) |
| I changed brand/device | Ask which, learn, let go |
| Delivery problem | Route to support, fix |
| My needs changed | Thank and let go gracefully |
| Other | Free text |

Respect the answer: no repeated asking, no pressure.

## 5. Failed subscription payments (involuntary churn)

- Card-expiry email before the next charge when the provider exposes the expiry date.
- Let the payment provider retry automatically for soft declines (insufficient funds, timeout). Don't retry hard declines (stolen card, closed account): ask for a new card.
- Strong Customer Authentication (SCA, PSD2) can require the customer to authenticate: send them a direct link to confirm.
- Sequence (illustrative, align with what the shop really does): day 0 "Votre paiement n'est pas passé, mettez à jour votre carte" → day 3 reminder → day 7 "Votre prochaine livraison est en attente" → then pause the subscription and send one last message with the reactivation link.
- Plain, non-blaming wording ("le paiement n'est pas passé", never "vous n'avez pas payé"). Only state consequences that are true.

## 6. Win-back of lapsed buyers

### Segment by recency (adjust to each product's real reorder interval)

| Segment | Definition | Approach |
|---|---|---|
| Due | Past their usual interval by up to 50 % | Reminder + one-tap reorder |
| Lapsing | 1.5–3× their usual interval | "Tout va bien ?" + ask for feedback, highlight what's new or improved |
| Lapsed | > 3× interval | One win-back email, an offer only if margins allow, then stop |
| Gone | Never opened the last 3 messages | Stop emailing (protects deliverability) |

Simple RFM view (Recency, Frequency, Monetary) helps rank who to contact first: high frequency + recent lapse = top priority.

### Win-back email (French, example)
> Objet : On a changé [X] depuis votre dernière commande
>
> Bonjour [Prénom],
> Votre dernière commande date du [date]. Depuis, nous avons [amélioration réelle : livraison 48 h, nouveau format, nouveau COA publié…].
> Si vous en avez besoin, votre panier habituel est prêt : [lien].
> Et si quelque chose ne vous a pas plu, répondez simplement à ce mail, je lis tout.
> [Prénom du fondateur]

One personal email from the founder often outperforms a designed one for small shops. A discount is a last step, not a first one, and should be real and time-bound only if the deadline is true.

## 7. Metrics (monthly)

| Metric | How |
|---|---|
| Repeat rate | Customers with ≥ 2 orders ÷ all customers (by first-order month cohort) |
| Time to 2nd order | Median days between 1st and 2nd order |
| Reminder conversion | Orders within 7 days of a reminder ÷ reminders sent |
| Subscription retention | Active subscriptions after 3 and 6 months, by start month |
| Payment recovery | Recovered failed payments ÷ failed payments |
| Win-back rate | Lapsed customers who reorder within 30 days of the campaign |

Compare cohorts, not totals. Don't invent benchmarks; build the shop's own baseline over 2–3 months, then improve against it. To test changes, see **ab-testing** (small-shop traffic often makes A/B tests too slow; sequential before/after with care can be enough).

## 8. Common mistakes

- Same reminder date for everyone instead of each customer's own interval.
- Subscription that is easy to start and hard to stop (illegal in France and kills trust).
- Discount in every reminder (trains customers to wait for codes).
- Emailing lapsed customers forever (hurts deliverability).
- Using health information to target (Glykéa) or dosing logic to time reminders (Novalyx).

## Guardrails

- **Glykéa**: supplies, not treatment. No claims about blood sugar, dosing or health outcomes; no medical advice; never tell a customer how often to change a patch, needle or sensor. Purchase history can reveal health data (GDPR special category): use it only for the customer's own service messages, don't upload it to ad platforms for lookalike or retargeting audiences, keep subject lines discreet.
- **Aqualyx**: lab/professional use; no medical or injection wording in reminders.
- **Novalyx**: Research Use Only. No human-use, dosing, cycles, protocols, health, fitness or anti-aging wording in any reminder or win-back. No subscriptions unless the user confirms their payment provider allows it.
- No fake urgency, fake stock levels or invented stats. Email/SMS only with valid consent or soft opt-in, unsubscribe in every message (CNIL rules).
- Legal points are summaries for orientation, not legal advice.

## Related skills

**emails** and **sms-whatsapp** (writing the sequences), **offers** and **pricing** (pack sizes, subscription benefit), **referrals** (turn repeat buyers into referrers), **analytics-tracking** (cohorts), **ab-testing**, **marketing-psychology**.
