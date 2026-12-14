---
name: sms-whatsapp
description: "Use when planning or writing SMS or WhatsApp Business messages for Glykéa, Aqualyx or Novalyx, or asking if a text is allowed or worth it: cart reminders, order updates, reorder, win-back, promos, French consent rules, sending hours (no Sundays/holidays), STOP mention, WhatsApp templates."
---

# SMS et WhatsApp Business (France / UE)

Adapted from coreyhaines31/marketingskills `skills/sms` (MIT licence, © Corey Haines), rewritten standalone for Novalyx/Aqualyx/Glykéa. US-only parts (TCPA, A2P 10DLC, short codes, US carriers) removed; French/EU consent, sending hours, STOP rules and WhatsApp Business added. Legal points summarised for guidance: the user should check current texts (CNIL, CPCE, AF2M, Meta policies) before launching.

Answer the user in French unless asked otherwise. Write messages in French.

## 0. Should this brand text at all?

| Brand | SMS marketing | WhatsApp marketing | Transactional (order/shipping) |
|---|---|---|---|
| **Glykéa** (consumers) | Yes, with opt-in; useful for reorder and order updates | Possible but check Meta's commerce/business policies on medical and healthcare products first | Yes |
| **Aqualyx** (pros) | Rarely useful; email is the main B2B channel | Useful for 1-to-1 pro support and quotes | Yes |
| **Novalyx** (RUO) | Only order/shipping updates and opt-in restock alerts to verified customers; no promotional blasts | **Don't use for marketing**: Meta's policies restrict drugs and similar products, and accounts get banned | SMS yes; WhatsApp risky |

Rule of thumb: SMS earns the right to interrupt only for messages that benefit from immediacy (shipping, cart still open, restock, an offer ending today). If it can wait 24 hours, send an email (see emails).

## 1. French and EU rules for marketing SMS

**Consent (CPCE art. L34-5, GDPR, CNIL)**
- Marketing SMS to individuals need **prior, specific, free consent**: separate unticked box ("J'accepte de recevoir des offres par SMS"), not bundled with email consent or the terms of sale.
- Exception ("soft opt-in"): existing customers, for similar products from the same seller, if they were given a free and simple way to refuse when their number was collected, and in every message.
- Keep proof: date, source (checkout, popup, keyword), exact text shown.
- Professionals (B2B) on a professional number: allowed if related to their job, with opt-out. Personal mobile of a pro = treat as consumer.
- Bloctel concerns phone calls, not SMS. Phone-call canvassing has its own stricter rules: don't mix them up.

**Opt-out (STOP) in every marketing SMS**
- Every commercial SMS includes a free way to unsubscribe, usually "STOP au 36XXX" (the short number provided by the SMS platform). Common short forms: "STOP 36XXX" or "Stop SMS 36XXX".
- If the sender is alphanumeric (e.g. "GLYKEA", max 11 characters), recipients can't reply to it, so the STOP short number is essential.
- Process STOP immediately and permanently; never re-import unsubscribed numbers.

**Sending hours (AF2M professional recommendations, followed by French SMS platforms)**
- Commercial SMS only **8 h – 20 h**, on working days (lundi au samedi).
- **Never on Sundays or public holidays** (jours fériés: 1er janvier, lundi de Pâques, 1er mai, 8 mai, Ascension, lundi de Pentecôte, 14 juillet, 15 août, 1er novembre, 11 novembre, 25 décembre; plus local holidays in Alsace-Moselle).
- Safer default for a small brand: weekdays 10 h – 19 h; avoid Saturday evening.
- Automated flows (cart reminder) must also respect these windows: a cart abandoned Saturday at 21 h gets its SMS Monday morning, or by email instead.
- Transactional messages (shipping, delivery) can go outside these hours if genuinely useful, but don't add promotions to them.

**Content**
- Identify the sender at the start ("Glykéa :") even with an alphanumeric sender.
- Real offers only: price reductions computed on the lowest price of the previous 30 days; offer conditions in the message or on the landing page.
- Glykéa: discretion. Lock screens show the message: no "diabète", "insuline", "glycémie". Use "vos fournitures", "votre réassort".

## 2. Message length and encoding (cost)

- 1 SMS = **160 GSM-7 characters**. Longer messages are split into 153-character parts, each billed.
- GSM-7 covers é, è, à, ù, É, Ç but **not** ê, â, î, ô, û, ç, ë, ï, œ, curly quotes ’ « », or emojis. One of these switches the whole message to Unicode: **70 characters** per SMS (67 per part).
- Practical: write in plain characters, use straight apostrophe ', avoid emojis, check the counter in the platform. Rephrase ("première" ok; "fenêtre" → avoid ê or accept the cost).
- "€" counts as 2 characters in GSM-7.
- The STOP mention ("STOP au 36XXX" ≈ 14 characters) is part of the count.

## 3. Core principles

1. **Every send costs money** (typically a few euro cents per SMS in France, depending on platform and volume). Segment; never blast the whole list.
2. **Opt-in quality beats list size.** A small list of people who asked for texts outperforms a big list of reluctant ones.
3. **Would they be glad to get this text?** If not, don't send.
4. **One message, one action, one link** (short link, branded domain if possible, UTM tagged: `utm_source=sms&utm_medium=sms&utm_campaign=...`). Say the action in words: "Votre panier : [lien]", "Recommander : [lien]".
5. **Sender first, STOP last.**
6. **Frequency**: 2–4 marketing SMS per month maximum for consumers; coordinate with email so the same offer doesn't arrive twice the same day.

## 4. Flows (templates in French, adapt brand name and links)

**Opt-in confirmation (immediately)**
> Glykéa : merci pour votre inscription aux SMS. Votre code -10 % : BIENVENUE10, valable 7 jours des 30 EUR. glykea.fr/x STOP au 36XXX

**Abandoned cart** (only with SMS consent; within sending hours)
- 1 h after: "Glykéa : votre panier vous attend (lingettes x2). Le retrouver : glykea.fr/p STOP au 36XXX"
- Second reminder by email rather than SMS. A third touch with an incentive only if margin allows, and not on the first message (it trains customers to wait).

**Order and shipping (transactional, no promo)**
> Aqualyx : votre commande 1234 est expediee. Suivi : aqualyx.fr/t

**Reorder reminder** (based on pack size and the customer's own past reorder interval, never on medical usage)
> Glykéa : il y a 5 semaines, vous aviez commande 100 lingettes. Besoin d'un reassort ? glykea.fr/r STOP au 36XXX

**Restock alert** (the person asked for it)
> Novalyx : le produit que vous suiviez est de nouveau disponible. novalyx.com/s STOP au 36XXX

**Win-back** (60–120 days without order, depending on usual interval): one SMS with something new or an offer with a real end date; follow-ups by email.

**Real deadline** (holiday shipping cut-off from the carrier, end of a real sale): one SMS the day before or the morning of.

## 5. WhatsApp Business

How it works:
- Use the **WhatsApp Business app** (solo, 1-to-1, free) or the **WhatsApp Business Platform/API** through a provider (automations, templates, paid per message).
- **Opt-in required** (WhatsApp policy + GDPR): the person explicitly agrees to receive messages from the brand on WhatsApp; say what kind of messages.
- **24-hour window**: after a customer writes to you, you can reply freely for 24 h. Outside it, only **pre-approved templates**.
- **Template categories**: marketing (promos, cart reminders), utility (order/shipping updates), authentication. Meta charges per delivered template; prices differ by category and country and change, so check the current rate card before planning volumes.
- **Quality rating**: blocks and reports lower it and can limit how many people you can message. Send less, more relevant.
- Provide an easy way to stop (e.g. "Répondez STOP" handled by the provider, or a quick-reply button) and honour it.

Best uses for these brands:
- Customer support and pre-sale questions (click-to-chat button on the site, opening hours shown).
- Pro quotes and reorders for labs (Aqualyx).
- Order updates (utility templates).
Avoid: mass promotions, health or treatment conversations (Glykéa: redirect medical questions to healthcare professionals), anything Novalyx-promotional.

Before investing time, have the user read Meta's WhatsApp Business Messaging Policy and Commerce Policy for their product category; if in doubt, keep WhatsApp for support only.

## 6. Collecting numbers

- At checkout: separate unticked box for SMS offers (order updates can be sent without it).
- Popup second step after email (see popups), with frequency and STOP mention: "Jusqu'a 4 SMS par mois. Desinscription : STOP au 36XXX."
- Never buy or rent phone lists; never add numbers from orders to marketing without consent or valid soft opt-in.

## 7. Platforms

French/EU SMS platforms (e.g. Brevo, Octopush, SMSFactor, or the SMS module of the shop's email tool) usually handle the STOP short number, sending-hour blocking and the character counter. Check: STOP handling, sending-hour restriction setting, EU data hosting, a DPA (contrat de sous-traitance), per-SMS price for France. Don't recommend switching tools unless asked, and don't create accounts.

## 8. Measurement

| Metric | What it tells you |
|---|---|
| Click rate | relevance of the message |
| Orders and revenue per SMS sent | is the channel profitable after cost |
| Unsubscribe rate per send | fatigue; above ~1–2 % per send, reduce frequency |
| Opt-in rate at checkout / popup | list growth |

Compare SMS subscribers with email-only customers on repeat orders before scaling. Test one thing at a time (send time, wording, with or without first name); see ab-testing.

## 9. Output format

1. **Compliance check first**: consent source, STOP, sending hours, brand rules. Flag blockers as **BLOQUANT**.
2. **Which flows to build first** for this brand and why.
3. **Each message**: trigger, delay, allowed sending window, text, character count and encoding (GSM-7 or Unicode), link, segment.
4. **Measurement plan**.

## 10. Common mistakes

- Sending marketing SMS on Sunday or after 20 h (automations forget this).
- Missing STOP mention, or alphanumeric sender with no way to reply.
- Bundling SMS consent with email or with the terms of sale.
- Emojis or ê/ç pushing the message into Unicode and doubling the cost.
- Discount in the first cart reminder.
- Promotions inside transactional messages.
- Health words visible on lock screens (Glykéa).

## Guardrails

- **Novalyx**: Research Use Only; texts limited to orders, shipping and requested restock alerts. No dosing, protocols, effects, health/fitness/anti-aging claims. No WhatsApp marketing.
- **Aqualyx**: professional/lab use; no injection or medical claims.
- **Glykéa**: supplies, not treatment; no blood-sugar, dosing or health-outcome claims, no medical advice; discreet wording; no segmenting by health condition (sensitive data).
- No fake urgency ("dernière chance" that isn't), invented stock or invented discounts.
- Draft only: don't send messages, connect platforms or create accounts.

Related skills: emails, popups, repeat-purchase, copywriting, copy-editing, analytics-tracking, ab-testing.
