---
name: cold-email
description: "Use when prospecting professional buyers by email (pharmacies, labs, universities, clinics, distributors, wholesalers) for Aqualyx or Glykéa: target list, personalized first email, follow-ups, deliverability, French/EU B2B rules, reply handling."
---

# Cold email B2B (prospection professionnelle)

Adapted from coreyhaines31/marketingskills `skills/cold-email` (MIT licence, © Corey Haines). Rewritten to work standalone for a solo e-commerce founder selling to professionals; vendor tool guides and reference files removed and the essentials inlined. Write emails in the recipient's language (French by default).

## 0. Is this allowed? (France/EU)

- B2B email prospecting without prior consent is allowed in France only if the message is about the recipient's profession (CNIL rule). Each email must say who is sending and give a simple, free way to opt out; honour opt-outs immediately and keep a suppression list.
- Use professional addresses found publicly (company site, professional directories) or from a lawful list provider. Never consumer addresses, never scraped personal emails.
- Tell people where you got their address if they ask. Keep a short record of source and date.
- B2C email (to patients, individuals) is NOT cold email: it needs prior consent. Use the emails skill for that.
- **Novalyx**: no cold outreach to individuals; only to verified institutions (labs, universities, CROs) and always with RUO wording. When in doubt, skip.

## 1. Who to email

Build a small, precise list (50–200) rather than a big one. Examples:
- **Aqualyx**: university and hospital labs, private analysis labs, cosmetics formulation labs, lab-supply distributors, compounding pharmacies.
- **Glykéa**: independent pharmacies, pharmacy groupings, home-care providers (prestataires de santé à domicile), diabetes associations' shops, mail-order health distributors.

For each prospect note: name, role, organisation, one real "trigger" (new lab opening, recent post, product they stock, job posting, event they attended).

## 2. The first email

Rules:
- 50–120 words. Plain text, no images, no attachments, at most one link (better: none).
- One person, one idea, one easy question.
- Open on them (the trigger), not on you. Then the problem you solve for people like them, one proof, a low-effort ask.
- Subject: 2–5 words, lowercase-looking, specific ("eau bactériostatique labo", "réassort lingettes pharmacie"). No clickbait, no "RE:" on a first email.
- Ask for interest, not a meeting: "Je vous envoie le tarif pro ?" beats "30 min mardi ?".

Template (French):

> Objet : [sujet précis]
>
> Bonjour [Prénom],
> [Déclencheur concret : j'ai vu que… / Votre officine propose déjà…]
> Beaucoup de [labos/pharmacies] comme le vôtre [problème réel : ruptures, délais, prix fournisseur, conditionnement inadapté].
> Chez [Marque], on [solution en une phrase] — [preuve vérifiable : délai, certification, conditionnement, client existant si autorisé].
> Je vous envoie la fiche et le tarif pro ?
>
> [Prénom Nom] — [Marque], [ville]
> Pour ne plus recevoir de message de ma part, répondez simplement « stop ».

Avoid AI tells: no "J'espère que vous allez bien", no "Je me permets de", no "solution innovante", no flattery, no fake familiarity, no em-dash chains, no generic compliments.

## 3. Follow-ups

3 follow-ups max over ~3 weeks (e.g. day 3, day 8, day 16), each adding something new: a useful fact, a different angle, a sample offer, then a short polite close ("Je ne vous relance plus — si le sujet revient, je suis là."). Stop at the first reply or opt-out.

## 4. Deliverability (so emails land in the inbox)

- Send from a secondary domain (e.g. `aqualyx-lab.fr`) with a real mailbox, so the main shop domain is protected. Set up SPF, DKIM and DMARC on it.
- Warm it up: start at ~10–20 emails/day, increase slowly; stay under ~50/day per mailbox.
- Verify addresses before sending; keep bounce rate under 2%.
- Turn off open and click tracking (it hurts deliverability and opens are unreliable anyway). Measure replies.
- Personalise every email; never send the same identical text to hundreds of people.

## 5. Handling replies

- Interested → answer within hours with exactly what was asked (price list, sample, COA/specs).
- "Not now" → ask when to come back, note the date.
- "Who handles purchasing?" → thank, contact that person mentioning the referral.
- Opt-out or annoyed → apologise briefly, remove, never contact again.

## 6. Measure and improve

Track per batch: sent, bounces, replies, positive replies, orders. Good targets: reply rate 5%+, positive 1–3%. Test one variable at a time (subject, trigger, offer) on at least ~100 sends per version before concluding.

## Guardrails

- Never invent proof, clients, certifications, stock levels or deadlines.
- No medical claims (Glykéa sells supplies, not treatment); no human-use wording for Novalyx.
- The user sends; never send emails without his explicit go-ahead.
