---
name: rgpd-shop
description: Use when checking or fixing GDPR/RGPD compliance on the Novalyx, Aqualyx or Glykéa shops (cookie banner under CNIL rules, privacy policy, data map, retention periods, marketing consent, customer requests to access or delete their data, processors like Stripe/BTCPay/email, data breach), or before adding any tracker, pixel, form or tool that touches customer data.
license: MIT (adapted from finsilabs/awesome-ecommerce-skills "gdpr-ecommerce", MIT)
---

# RGPD for the three shops

Source: adapted from `gdpr-ecommerce` in finsilabs/awesome-ecommerce-skills (MIT). Rewritten for a French seller running a custom React/Vite shop on Vercel with no customer database: customer data lives in Stripe, BTCPay, the order mailbox (SMTP) and the bank account. Shopify/WooCommerce parts removed; French/CNIL rules added.

Not legal advice. When a point is unclear or high-stakes (health data, a breach, a regulator letter), say so and suggest a lawyer or the CNIL guides (cnil.fr).

## Step 0 — Know where the data actually is

Before advising, read the code (`api/*.mjs`, `src/App.jsx`, `index.html`) and build this map. Do not guess.

| Where | What it holds | Why (legal basis) |
|---|---|---|
| Stripe (Checkout session + payment metadata) | name, email, address, phone, items, amount | contract (Art. 6.1.b) |
| BTCPay invoices | email, order details | contract |
| Order mailbox (notify/order/followup emails) | full order + address | contract |
| Bank account (virement) | payer name, IBAN, amount | contract + legal obligation |
| Newsletter / email tool (if any) | email, consent proof | consent (Art. 6.1.a) or soft opt-in (see Step 4) |
| Analytics / pixels (GA4, Meta, TikTok) | cookies, device, pages, events | consent |
| Vercel logs | IP, URLs | legitimate interest (security), short retention |

Every new form, script or third-party tool = add a row first.

## Step 1 — Cookie banner (CNIL rules)

Check the existing banner in `src/App.jsx` against these points:

- Nothing non-essential loads before a choice. Pixels and analytics must be blocked until "Accepter". Test it: open the site in a fresh private window, check the Network tab, nothing from google-analytics, facebook, tiktok before consent.
- "Tout refuser" must be as visible and as easy as "Tout accepter" (same level, same style, one click). A small "continuer sans accepter" link is accepted by the CNIL; a hidden refuse option is not.
- Purposes listed in plain words (mesure d'audience, publicité), with a way to choose per purpose.
- Consent can be withdrawn as easily as given (a "Cookies" link in the footer that reopens the banner).
- Remember the choice (refusal too) and do not re-ask before about 6 months (CNIL recommendation).
- Tracker lifetime max 13 months; consent proof (date, choice, banner version) kept.
- Strictly necessary items (cart, language, the consent choice itself, payment security) need no consent.

Ready-to-use banner text (FR):
> Nous utilisons des cookies pour mesurer l'audience et, si vous l'acceptez, pour la publicité. Vous pouvez tout refuser, tout accepter ou choisir. Votre choix est modifiable à tout moment via le lien « Cookies » en bas de page.
> [Tout refuser] [Choisir] [Tout accepter]

## Step 2 — Glykéa: purchase data can be health data

Buying diabetes supplies (syringes, CGM patches, insulin cooling pouches) can reveal that a person or their child has diabetes. Treat Glykéa order data as sensitive (Art. 9):

- Do not send product-level or category-level events (view_item, add_to_cart with product names, "diabète" page views) to Meta, TikTok or Google Ads. A purchase value event without product details is the safest option if ads are used at all, and only after consent.
- Never build ad audiences or lookalikes from Glykéa customer lists.
- Do not put the product name in email subject lines visible on lock screens unless the customer chose it ("Votre commande Glykéa" is fine; "Vos aiguilles à insuline" is not).
- Keep a written register of processing for Glykéa (Step 6): the small-business exemption does not apply to sensitive data.
- Customer service: never ask for medical details; if a customer volunteers them, don't store them beyond what's needed to answer.

Novalyx: buyers are researchers/labs (RUO). Keep only what's needed for the order and B2B checks. Aqualyx: standard rules.

## Step 3 — Retention periods (France)

| Data | Keep | Then |
|---|---|---|
| Invoices and accounting records | 10 years (Code de commerce L123-22) | delete |
| Order details needed for warranty/disputes | 5 years (limitation period) | anonymise or delete |
| Prospect/newsletter contacts who never bought | 3 years after last contact (CNIL) | delete or ask again |
| Customer marketing data | 3 years after last purchase | delete |
| Consent proof | as long as the consent is used + limitation period | delete |
| Analytics cookies | 13 months max | expire |
| Server/security logs | 6 to 12 months | delete |
| Fraud blocklist entries | as short as possible, justify each | delete |

Put these numbers in the privacy policy (Step 5).

## Step 4 — Marketing consent

- B2C email/SMS: opt-in with an unticked box, separate from accepting the CGV. Exception (soft opt-in, CPCE L34-5): an existing customer may receive emails about similar products from the same brand if they were told at checkout and could refuse right there, and every email has a one-click unsubscribe.
- B2B (labs, pharmacies, distributors): professional email about their job is allowed without prior consent, with a clear way to opt out (see cold-email skill).
- Keep proof: date, form, exact text shown, IP if available.
- Unsubscribe processed immediately; never re-add.
- One brand's consent does not cover the other brands.

Checkout box text (FR):
> ☐ Je souhaite recevoir les offres et nouveautés de [marque] par e-mail. Désinscription en un clic à tout moment.

## Step 5 — Privacy policy (politique de confidentialité)

Must state, per brand: who is responsible (company name, address, contact email), what data, why, legal basis, how long (Step 3), who receives it (Stripe, BTCPay host, email provider, Vercel, carrier, accountant), transfers outside the EU and the safeguard (e.g. Stripe US: EU-US Data Privacy Framework / standard contractual clauses), rights (access, rectification, erasure, objection, portability, limitation), how to use them (an email address), and the right to complain to the CNIL. Write it in plain French; check every recipient in the policy is real and every real recipient is listed.

## Step 6 — Register and processors

- Register of processing (Art. 30): one table per brand, like Step 0 plus retention and security measures. Required for Glykéa (sensitive data) and recommended for all. A spreadsheet is enough; the CNIL provides a template.
- Processors: Stripe, the email/SMTP provider, Vercel, the BTCPay host (if not self-hosted), any newsletter or analytics tool. Each needs a data processing agreement (DPA). Most offer it in their terms or dashboard: accept it and note the date. Self-hosted BTCPay = you are the host, so secure it yourself.

## Step 7 — Customer requests (access, deletion, correction)

Deadline: one month from receipt (extendable by two months for complex cases, with a reason given within the first month). Free of charge.

1. Verify identity lightly: the request must come from the email used for the order (or ask for the order number). Don't ask for an ID card unless there is real doubt.
2. Search every place in Step 0: Stripe (search by email), BTCPay (invoice search), the mailbox, the bank, the newsletter tool, analytics if identifiable.
3. Access: send a readable summary (CSV or PDF) of what you hold, why, how long, who received it.
4. Deletion: delete marketing data, newsletter entry, mailbox threads not needed for accounting. Keep invoices and accounting records for the legal period and tell the customer why. In Stripe, deleting a Customer object does not delete past payments: tell them payment records are kept for legal obligations.
5. Log the request and the answer (date, what was done).

Reply template (FR):
> Bonjour, nous avons bien reçu votre demande du [date]. Nous avons supprimé vos données de prospection et de newsletter ainsi que nos échanges par e-mail. Conformément à nos obligations comptables, la facture de votre commande [n°] est conservée 10 ans puis supprimée. Vous pouvez saisir la CNIL (cnil.fr) si vous estimez que vos droits ne sont pas respectés. Cordialement, [nom], [marque]

## Step 8 — Data breach

Leaked API key, hacked mailbox, exposed order export, lost phone with order emails:
1. Contain now (rotate keys in Vercel/Stripe/BTCPay, change passwords, enable 2FA).
2. Notify the CNIL within 72 hours of becoming aware if there is a risk for people (notifications.cnil.fr). When in doubt for Glykéa data, notify.
3. If the risk is high (health data, addresses + names exposed), inform the customers concerned in plain words.
4. Record every breach, even minor ones, in an internal log.

## Code checks for this repo

- Secrets only in Vercel environment variables, never in the public GitHub repo. Grep for `sk_live`, `rk_live`, `API_KEY` values before every commit.
- No customer data in URLs, logs, `console.log`, or analytics event parameters (no email, name or address in GA4/Meta events).
- Forms send only the fields needed; mark optional fields as optional (phone).
- Third-party scripts in `index.html` load only after consent.

## Never

- Pre-ticked consent boxes, consent bundled with the CGV, cookie walls.
- Tracking before consent, or ignoring a refusal.
- Selling or sharing customer lists between brands or with partners without consent.
- Health inferences on Glykéa customers for marketing.
- Promising "100 % conforme RGPD" in marketing copy.
