---
name: emails
description: "Use when planning, writing or fixing automated customer emails for Novalyx, Aqualyx or Glykéa: welcome, abandoned cart, post-purchase, reorder reminders, win-back, newsletters, subject lines, timing, GDPR/CNIL consent and unsubscribe rules."
---

# Emails e-commerce (flows automatiques et campagnes)

Adapted from coreyhaines31/marketingskills `skills/emails` (MIT licence, © Corey Haines), rewritten standalone for Novalyx/Aqualyx/Glykéa. SaaS onboarding, trials, billing and vendor tool lists removed; e-commerce flows and French/EU consent rules added.

Answer the user in French unless asked otherwise. Write the emails themselves in French (vouvoiement by default; tutoiement only if the brand already uses it). The user works from a phone: keep deliverables copy-pasteable, one email per block.

## 0. Can we send it? (consent first)

French law (CPCE art. L34-5, CNIL guidance) for emails to individuals:

| Email | Consent needed? |
|---|---|
| Order confirmation, shipping, invoice, delivery problem, password reset | No (transactional). Keep them free of promotions beyond one discreet line. |
| Newsletter, promo, product launch to a prospect | Yes: prior, free, specific, unticked checkbox. |
| Promo to an existing customer about **similar products** from the same brand | Allowed without fresh consent ("soft opt-in") only if they could refuse at checkout (unticked box or clear opt-out) and every email offers one-click unsubscribe. |
| Abandoned cart reminder | Treat as marketing. Send to customers under soft opt-in or to people who consented. For anonymous visitors you only have an email if they typed it; capture consent at that point. |
| Review request after purchase | Keep it tied to the order, neutral, no promo. If it carries an offer, treat as marketing. |
| B2B (labs, pharmacies) | Allowed without consent if the content relates to the recipient's profession; opt-out in every email. See cold-email for prospecting. |

Every marketing email: who is sending (brand + legal entity in footer), a working unsubscribe link (one click, no login), the physical/legal address. Honour unsubscribes immediately and never re-import them.

Keep proof of consent: date, source (form, checkout), text of the checkbox. Double opt-in is not mandatory in France but protects list quality; recommend it for popup signups.

**Discount wording (price-reduction rule, Code de la consommation L112-1-1):** a "-20 %" must be calculated on the lowest price charged in the 30 days before the discount. Never invent a "prix barré".

## 1. Before drafting, gather

1. Brand and audience (consumer, lab, pharmacy).
2. Flow or campaign? What triggers it, what stops it (purchase, unsubscribe, reply)?
3. One goal per email (buy, reorder, review, reply).
4. Real assets available: product photos, genuine reviews, COA/lab documents, shipping times, return policy, current offer. Never invent any of these: mark `[À FOURNIR : ...]`.
5. Platform in use (Brevo, Klaviyo, Shopify Email, Resend...) only to know what triggers exist. Don't recommend switching tools unless asked.

## 2. Core principles

- **One email, one job, one main button.** Secondary links are fine (FAQ, support), not a second offer.
- **Useful before asking.** Order help, storage tips, reorder timing: things a customer is glad to receive.
- **Fewer, better.** A solo founder should run 4–5 solid flows before any weekly newsletter.
- **Each email adds something new.** Don't repeat the same argument with a new subject line.
- **Segment by behaviour, not by guesses.** Purchased / not purchased, product bought, B2B vs B2C, last order date.
- **Plain and personal beats designed.** A short text-style email from "Prénom de [marque]" often outperforms a heavy template, and lands in the primary inbox more often.

## 3. The core e-commerce flows (build in this order)

### 3.1 Welcome (after newsletter / popup signup)
Trigger: signup. Exit: first purchase.
1. **Immediately**: deliver what was promised (code, guide), say what they'll receive and how often. One button to the shop or bestseller.
2. **Day 2**: the brand's real reason to exist (sourcing, quality control, fast shipping from France). Proof only if real.
3. **Day 4**: answer the top objection (delivery time, documentation, returns, how to choose).
4. **Day 6–7**: reminder of the welcome offer if one exists, with its real expiry date. Then stop.

### 3.2 Abandoned cart (highest return for e-commerce)
Trigger: cart with email captured, no order. Exit: order placed.
1. **1 hour**: "Votre panier vous attend". Show the items, price, delivery cost, link back to the cart. No discount.
2. **24 hours**: answer the likely hesitation (shipping times, documentation, payment security, returns). Optional genuine review.
3. **48–72 hours (optional)**: last reminder. A small incentive only if margin allows and only if you are fine training customers to wait; free shipping is often enough.
Never claim "stock bientôt épuisé" unless the stock level is real and current.

### 3.3 Browse abandonment (optional)
Trigger: logged-in or identified visitor viewed a product twice without adding to cart. One email, 2–4 h later, product + one helpful detail. Marketing consent rules apply.

### 3.4 Post-purchase
Trigger: order paid.
1. **Immediately (transactional)**: confirmation, recap, delivery estimate, contact.
2. **Shipped (transactional)**: tracking link.
3. **Delivery + 2 days**: how to store/use the product correctly within brand limits (storage temperature, shelf life, how to read the COA). No upsell yet.
4. **Delivery + 7–10 days**: review request (see review rules below).
5. **Delivery + 14 days (marketing)**: one complementary product, chosen from what they bought (e.g. Glykéa: wipes after syringes; Aqualyx: a second format).

### 3.5 Reorder reminder (consumables)
Trigger: estimated consumption date of the last order. Ask the user for realistic usage durations per pack size; do not guess from health or dosing assumptions.
- **Glykéa**: "Votre dernière commande de lingettes date de 5 semaines. Besoin de réassort ?" Base it on pack size and the customer's own past reorder interval, never on medical usage.
- **Aqualyx (pros)**: reorder at the customer's typical interval; offer a quote/standing order for labs.
- **Novalyx**: reorder based on past interval only. No reference to "cycles", "protocols" or usage.
One email, optional second 7 days later. Exit on purchase.

### 3.6 Win-back
Trigger: no order for 2–3x the customer's usual interval (e.g. 90–120 days).
1. Check-in: what's new (new formats, faster shipping, restock).
2. 7 days later: an offer if you have one, with a real end date.
3. 7 days later: "On arrête de vous écrire ?" with a one-click "keep me subscribed" link. No answer → stop marketing emails (list hygiene, deliverability).

### 3.7 Campaigns (newsletter, launches, sales)
Max 2–4 per month for a small list. Each one has a single reason: restock, new product, seasonal need (Glykéa: summer heat and insulin cooling pouches; travel season), a real sale with a real end date.

## 4. Review requests (French rules)

- Ask all buyers, not only happy ones. Never filter, reword or delete negative reviews to look better.
- If you give something in exchange for a review, it must be disclosed next to the review, and you must not condition it on a positive rating.
- Show on the site whether and how reviews are checked (Code de la consommation L111-7-2).
- Never write reviews or testimonials yourself, never "sample" ones that could ship. Use `[AVIS CLIENT RÉEL]` placeholders.

## 5. Writing the email

**Structure:** reason for writing (first line) → why it matters to them → the useful content → one button → human sign-off (a first name).

**Subject lines**
- 30–50 characters (mobile shows ~35), clear over clever, keep the offer's condition in it ("-10 % sur les lingettes jusqu'au 20/12", not "-10 %").
- No fake "RE:" / "TR:", no false urgency, no ALL CAPS, at most one emoji and test it.
- Glykéa: discretion. Avoid the word "diabète" in subject and preview text (they show on lock screens). Prefer "Votre réassort Glykéa".
- Patterns that work: direct ("Votre commande est partie"), useful ("Comment conserver vos pochettes l'été"), specific question ("Encore 2 boîtes de lingettes ?").

**Preview text:** 40–90 characters, completes the subject, never repeats it.

**Length:** transactional 50–120 words, flow emails 80–200, educational up to 300.

**Format:** mobile first, paragraphs of 1–3 lines, one button (verb + what they get: "Voir mon panier", "Recommander mes lingettes"), alt text on images, real text not images of text.

**Avoid AI tells** (readers spot them and stop trusting the claims):
- "Ce n'est pas X, c'est Y", "Pas de X, pas de Y, pas de Z" lists.
- Self-answered questions ("Le résultat ? ...") and colon reveals.
- Stock openers: "J'espère que vous allez bien", "Bonne nouvelle !", "Dans un monde où...".
- Sign-off filler: "N'hésitez pas à nous contacter pour toute question." Ask one specific thing or end.
- Exclamation marks everywhere, em dashes in subject lines.

## 6. Deliverability basics

- Send from your own domain with SPF, DKIM and DMARC set up (ask the user to check in their email platform; don't do it for them).
- Warm up a new domain: start with engaged subscribers, small volumes.
- Remove hard bounces immediately; suppress people with no opens/clicks for 6 months after the win-back flow.
- Keep a plain-text version. Limit images and links. Avoid spammy wording ("GRATUIT !!!").
- Health/research vocabulary can trigger filters: keep it factual.

## 7. Fixing an existing email or flow

Change only what is wrong or what was asked (a claim the facts don't support, a compliance problem, the tone, length). Keep correct specifics, structure and timing. Don't add emails or claims that weren't requested.

## 8. Output format

```
Flow : [nom]
Déclencheur : [...]
Objectif : [...]
Sortie : [achat, désinscription, ...]
Consentement requis : [transactionnel / soft opt-in / opt-in]

Email [n] – [rôle]
Envoi : [délai]
Objet : [...]
Pré-header : [...]
Corps : [texte complet]
Bouton : [texte] → [page]
Condition / segment : [...]
```
If the user asks for "just the emails", deliver only the emails.

Then a short metrics plan: open rate is unreliable since Apple Mail Privacy Protection, so judge flows by clicks, orders and revenue per recipient, unsubscribe rate (<0.5 % per send is healthy) and complaint rate (<0.1 %).

## 9. Questions to ask if missing

1. Which brand, which customers (individuals or pros)?
2. What triggers the flow and what platform sends it?
3. What do you already send? Current results?
4. What real proof do you have (reviews, documents, delivery times)?
5. Is there an offer, its exact conditions and end date?

## Guardrails

- **Novalyx**: products are for research use only (RUO), not for human or veterinary use. No dosing, protocols, "cycles", results, health, fitness, anti-aging or body claims, no before/after, no "how I use it" stories. Educational content stays on lab topics: storage, handling, certificates of analysis, purity testing. Include the RUO statement in every marketing email footer. Only email people who identified as researchers/professionals or customers.
- **Aqualyx**: lab and professional use. No injection, medical or "for reconstituting your medication" claims.
- **Glykéa**: supplies, not treatment. No claims about blood sugar, dosing, insulin effects or health outcomes, no medical advice. Purchases can reveal a health condition (sensitive data under GDPR art. 9): don't label or segment people as "diabétiques", don't share lists, keep subjects discreet.
- No fake scarcity, countdowns that reset, invented reviews, invented stats or invented "prix barrés".
- Don't send anything, create accounts or connect tools: draft, and let the user send.

Related skills: popups (signup capture), lead-magnets (what to give for an email), sms-whatsapp (texts alongside emails), copywriting and copy-editing (the copy itself), repeat-purchase, ab-testing.
