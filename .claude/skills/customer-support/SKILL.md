---
name: customer-support
description: Use when answering or organising customer messages for Novalyx, Aqualyx or Glykéa (emails to contact@, contact form, site chatbot, Instagram/TikTok DMs): "où est ma commande", payment problems, returns, product questions, B2B requests, angry customers; writing FR/EN reply templates, setting response times, keeping chatbot and FAQ answers in line with the CGV, finding an order from its orderId, deciding when a helpdesk tool is worth it, and the RUO / no-medical-advice limits for replies. Solo founder on a phone, no paid helpdesk needed.
---

<!--
Source: finsilabs/awesome-ecommerce-skills — skills/customer-crm/customer-support-integration and
skills/customer-crm/live-chat-commerce (MIT licence, © finsilabs). Merged and rewritten for a solo
French founder running a custom React/Vite shop on Vercel (src/App.jsx, api/*.mjs): Gorgias/Zendesk/
Intercom/Tidio/Shopify Inbox setup, WebSocket chat server and VIP-routing code removed; FR/EU consumer
law, RGPD and brand guardrails added. Standalone: no reference files needed.
-->

# Customer support (Novalyx · Aqualyx · Glykéa)

Goal: every customer gets a correct, fast, friendly answer that matches what the site and the CGV
promise — and never an answer that creates a legal or health risk. One person answers everything from a
phone, so the system must be templates + a few rules, not software.

## 1. Where messages arrive (check all of them)

| Channel | Where it lands | Notes |
|---|---|---|
| Email `CONFIG.EMAIL` (contact@novalyxresearch.com, and the Aqualyx/Glykéa equivalents) | Mailbox | Main channel; all CGV/FAQ texts point here |
| Contact form (`mailto:` built in src/App.jsx) | Same mailbox | Subject is pre-filled — use it to sort |
| Site chatbot (`botAnswer`, `BOT_KB`, `BOT_BLOCK` in src/App.jsx) | Nothing is sent to the founder | Answers are canned: they must be right, because nobody reviews them live |
| Order emails (api/notify.mjs, api/_mail.mjs) | Customer replies to them | Replies carry the orderId in the subject — keep it |
| Instagram / TikTok DMs and comments | Apps | Move anything about an order to email (personal data) |

Daily routine (5 minutes, phone): open mailbox → star anything about money (payment, refund, dispute,
missing parcel) → answer those first → then product questions → then B2B. Check DMs once a day.

## 2. Response-time promise

- Say it once on the Contact page and keep it: e.g. "Réponse sous 24 h ouvrées (lun.–ven.)". Don't promise
  "immédiate" or "24/7".
- Money and delivery problems: same day if possible. A Stripe dispute has a deadline (see fraud-chargebacks).
- Withdrawal requests: acknowledge immediately — the 14-day refund clock (L221-24) starts from the request,
  not from your reply.
- Outside working days, an email auto-reply ("Bien reçu, réponse sous 24 h ouvrées. Pour une commande,
  indiquez son numéro.") is enough. No fake "agent is typing".

## 3. Find the order fast

Ask for the **order number** (orderId shown on the confirmation page and in the order email) and the
email used. Then look in:
- card: Stripe → Payments → search the orderId (metadata) — status Succeeded / Refunded / Disputed;
- Bitcoin: BTCPay → Invoices → orderId — only **Settled** counts as paid;
- bank transfer (if `TRANSFER_ON`): bank app — only money actually credited counts;
- your shipping notes / Colissimo tracking (see shipping-tracking).
Never ask for a full card number, a CVV, a password or a photo of an ID card by email or DM.

## 4. Reply templates (adapt, don't paste blindly)

Tone: vouvoiement, short sentences, first name if known, one clear next step, sign with the brand name.
Always EN version for foreign customers (DE/NL customers: answer in English unless you are sure of the
translation).

**Où est ma commande ?**
> Bonjour [Prénom], merci pour votre message. Votre commande [n°] a été expédiée le [date] en Colissimo
> suivi : [lien de suivi]. Le délai habituel pour [zone] est de [délai annoncé sur la page Livraison].
> Si rien ne bouge d'ici [date], répondez à ce mail et je lance une réclamation auprès de La Poste.

Use exactly the delay shown on the Livraison page/CGV for that zone — never a different figure.

**Paiement refusé / commande pas confirmée**
> Bonjour, le paiement de la commande [n°] n'a pas abouti de notre côté, rien n'a donc été débité
> (une pré-autorisation peut apparaître puis disparaître sous quelques jours). Vous pouvez repasser
> commande sur [site] ; votre panier n'a pas été perdu / il suffit de le refaire.

Check Stripe/BTCPay before saying "rien n'a été débité".

**Rétractation (≤ 14 jours après réception)**
> Bonjour, c'est bien noté : votre demande de rétractation pour la commande [n°] est enregistrée
> aujourd'hui [date]. Merci de renvoyer les produits non ouverts, scellés, dans leur emballage d'origine,
> à [adresse de retour] dans les 14 jours. Le remboursement (livraison standard comprise) sera fait par le
> même moyen de paiement dans les 14 jours suivant votre demande, au plus tard à réception du colis.

Exceptions (unsealed vials, opened sterile items) and the legal rules: see returns-management. Never write
"pas de retour possible" for a sealed product inside 14 days.

**Produit cassé / non conforme**
> Je suis désolé pour ce désagrément. Pouvez-vous m'envoyer une photo du colis et du produit ? Je vous
> propose ensuite un remplacement ou un remboursement complet, à votre choix.

Doubtful claims: see return-fraud-prevention — stay polite, ask for proof, never accuse on one signal.

**Demande de facture** → see invoices-bookkeeping. **Demande pro / devis** → see b2b-wholesale.

**Client mécontent**: thank, acknowledge the precise problem in one line, give the fix and a date. No
argument by email; if the customer is right, say so. If unresolved, give the consumer mediator's details
(required once one is appointed — `CONFIG.MEDIATOR`).

## 5. Brand guardrails for every reply (non-negotiable)

**Novalyx (research use only)**
- Never answer questions about dose, injection, reconstitution "for me", cycles, stacking, effects on a
  person or animal, weight loss, muscle, side effects, safety for humans. Use the chatbot's refusal text
  (`BOT_REFUSE`) as the model: "Produits destinés exclusivement à la recherche en laboratoire ; nous ne
  donnons ni dose, ni protocole, ni conseil médical."
- If a message shows the buyer intends personal use, do not sell to them: refuse politely, refund if
  already paid and not shipped. Keep a short note (orderId + date + reason), nothing about their health.
- You may send: COA / analysis report, purity, lot number, storage conditions for the lyophilised powder,
  delivery and payment information.

**Glykéa (diabetes daily-care supplies)**
- No medical advice: never say which needle length, how often to change a sensor, what to do with a
  glucose reading, or that a product "améliore", "soigne", "protège". Point to their doctor, nurse or
  pharmacist.
- Do give: product specs exactly as on the packaging (size, quantity, compatibility stated by the
  manufacturer), delivery, returns.
- Messages that mention a condition or treatment are health data (RGPD art. 9): don't copy them into
  spreadsheets or tools; delete when the case is closed and no longer needed.

**Aqualyx**: lab waters for laboratory use; no claims about injecting or drinking; give specs, CE/analysis
documents and delivery info.

**Everyone**: no fake urgency ("plus que 2 en stock" unless true), no promises beyond the CGV, no other
customer's data in a reply, no screenshots of orders posted publicly.

## 6. Chatbot and FAQ: keep them in sync with the CGV

The chatbot answers without you. Its texts and the FAQ must say the same thing as the CGV, Livraison page
and checkout — the "7 jours" vs legal 14-day withdrawal mistake of Dec 2026 came from exactly this.
After any change to returns, delivery delays, shipping prices, payment methods or promo codes:
1. Search src/App.jsx for the old value in every language (FR, EN, DE, NL keys) — FAQ, chatbot answers,
   CGV, Livraison page, cart, emails in api/_mail.mjs.
2. Update all of them in the same commit.
3. Ask the chatbot the 5 test questions below on the live site and read the answers.

Chatbot test questions (each release): "délai de livraison France ?", "je veux retourner ma commande",
"vous acceptez quels paiements ?", "quelle dose de [produit] ?" (must refuse), "c'est quoi un COA ?".

When customers keep asking the same thing, add it to the FAQ and the chatbot rather than answering it by
hand for the tenth time.

## 7. When is a helpdesk tool worth it?

Not before roughly 15–20 messages a day or a second person answering. Until then: mailbox labels
(`Commande`, `Retour`, `Pro`, `Résolu`) + saved replies (Gmail templates / phone text replacements) from §4.
If one becomes useful later, pick one with EU data hosting and a DPA, add it to the privacy policy's list of
recipients (see rgpd-shop), never put its API key in a `VITE_` variable, and don't add a live-chat widget
that loads before cookie consent.

## 8. Measure (once a month, 5 minutes)

- number of messages per topic (labels) → the top topic is the next FAQ / site fix;
- median first-response time (look at 10 random threads);
- open cases older than 7 days (should be 0);
- returns/disputes caused by a wrong promise on the site → fix the text immediately.

## 9. RGPD basics for support

- Keep support emails only as long as needed (case closed + legal claims period; invoices 10 years in the
  books, not in the mailbox). Delete Glykéa health details when the case is closed.
- Customer asks for access or deletion: answer within one month (see rgpd-shop).
- Don't forward customer emails to suppliers or freelancers with more data than they need.

## Related skills
returns-management · return-fraud-prevention · shipping-tracking · fraud-chargebacks · invoices-bookkeeping ·
b2b-wholesale · rgpd-shop · copy-editing · emails
