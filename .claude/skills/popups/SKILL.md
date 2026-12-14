---
name: popups
description: "Use when creating or fixing popups, slide-ins, sticky bars or banners on the Novalyx, Aqualyx or Glykéa shops: email/SMS signup, welcome offer, exit intent, cart reminder, announcements, triggers and frequency, mobile UX, CNIL consent, Google intrusive-interstitial rule."
---

# Popups, slide-ins et bandeaux

Adapted from coreyhaines31/marketingskills `skills/popups` (MIT licence, © Corey Haines), rewritten standalone for Novalyx/Aqualyx/Glykéa. SaaS strategies removed; honest-urgency rules, CNIL consent, mobile and Google interstitial guidance added.

Answer the user in French unless asked otherwise. Popup copy in French. The shops are React sites on Vercel and most traffic is mobile (TikTok): design mobile first.

## 1. First question: does it need to be a popup?

A popup interrupts. It earns that only if the offer is worth more to the visitor than the interruption costs. Often a better first move:
- an inline signup block on product and blog pages,
- a sticky bottom bar (small, dismissible),
- a click-triggered modal ("Recevoir le guide" button opens the form).
Use full modals sparingly, and never more than one per visit.

## 2. Gather context

1. Goal: email signup, SMS signup, lead magnet, first-order offer, announcement (shipping delay, holiday closure), cart reminder.
2. Traffic: share of mobile, sources (TikTok, Google, email, ads), new vs returning.
3. Pages: home, product, blog, cart. Checkout is always excluded.
4. Incentive available and its real conditions (amount, minimum order, end date).
5. Current results if a popup already runs (views, signups, closes).

## 3. Triggers

| Trigger | Use for | Notes |
|---|---|---|
| Click (user opens it) | Lead magnets, pro quote, back-in-stock alert | No annoyance; highest conversion. Best default. |
| Scroll 40–60 % | Blog posts, long product pages | Shows engagement. |
| Time 30–60 s | General signup | Never under 10 s. |
| Exit intent (desktop) | Last-chance signup or reminder | Mouse leaving the window. Not available on mobile. |
| Mobile "exit" substitutes | Fast scroll up, back-button area, tab switch | Use gently; never hijack the back button (Google and users punish it). |
| Pages viewed ≥ 2–3 | Visitors comparing products | "Besoin d'aide pour choisir ?" |
| Cart value / cart idle | Free-shipping threshold, help | "Plus que 8 € pour la livraison offerte" as a bar, not a modal. |

## 4. Popup types and how to do them right

**Email signup** — clear benefit (what they get, how often), email field only, unticked consent where needed, one button ("Recevoir mon code -10 %"), "Non merci" link.

**Lead magnet** — show the guide/checklist (cover image), specific promise, email only, deliver immediately on the thank-you screen and by email. See lead-magnets.

**First-order offer** — state amount and conditions in the popup ("-10 % dès 30 € d'achat, valable 7 jours"), one code per customer, code shown on screen and emailed.

**Exit intent** — different from the entry popup; answer a hesitation (delivery time, documentation, returns) rather than always discounting.

**Announcement bar** — one message, dismissible, time-limited: shipping cut-off before holidays, free shipping threshold, restock. Remove when it's no longer true.

**Slide-in** — corner or bottom, doesn't block content; good for help/chat, back-in-stock, newsletter on blog.

**SMS / WhatsApp capture** — second step after email, separate unticked box, mention frequency and STOP. See sms-whatsapp.

## 5. Honest urgency only

Allowed (because true):
- a real end date for an offer ("jusqu'au dimanche 22 décembre 23 h 59"),
- a real carrier cut-off ("Commandez avant le 18/12 pour une livraison avant Noël" if the carrier's dates support it),
- real stock levels pulled live from inventory, if shown at all.

Forbidden (misleading commercial practice under French law and EU Omnibus rules):
- countdown timers that restart for each visitor or each visit,
- "plus que 3 en stock" not linked to real stock,
- "12 personnes regardent ce produit" invented or inflated,
- fake "prix barré" (a reduction must be computed on the lowest price of the previous 30 days),
- guilt-trip decline links ("Non, je préfère payer plus cher").

## 6. Consent and privacy (CNIL / GDPR)

- **Order of appearance**: the cookie banner comes first. Never stack a marketing popup on top of it, and don't block the site behind a signup.
- **Cookie consent**: targeting popups using analytics, ad pixels or cross-session tracking (retargeting, "viewed X times" across visits, ad-source personalisation using third-party cookies) need consent under the CNIL cookie rules. Storing only a dismissal flag or frequency counter in localStorage, with no identifier, to respect the visitor's choice is low-risk; keep it minimal and mention it in the cookie policy.
- **Signup form**: email field + a short notice: who collects, why (newsletter/offers), how often, how to unsubscribe, link to the privacy policy. Marketing consent box unticked if combined with something else (e.g. a contest or a lead magnet that isn't the newsletter itself).
- **Separate consents** for email and SMS, never pre-ticked. Keep proof (date, form, text shown).
- **Glykéa**: don't ask health questions (type of diabetes, treatment) in a popup; it's sensitive data and not needed.
- **Novalyx**: if asking a qualifying question, ask about the research context ("Laboratoire / université / entreprise"), never about personal use.

## 7. Mobile and Google intrusive interstitials

Google may rank lower pages whose main content is hard to reach on mobile right after arriving from search. Avoid on mobile:
- a popup covering the main content immediately on landing or while reading,
- a standalone interstitial the visitor must dismiss before seeing content,
- layouts where the above-the-fold looks like an interstitial with the content pushed below.

Acceptable: cookie/consent banners, legally required or reasonable age/usage confirmations (e.g. Novalyx "Je confirme acheter pour un usage de recherche" gate if the user chooses it), small banners using a reasonable share of the screen, click-triggered modals.

Mobile design rules:
- bottom sheet or small centred card, not full screen,
- close button ≥ 44×44 px, visible, top right, plus "Non merci" text link, plus tap outside and Esc to close,
- email field with `type="email"` and `autocomplete="email"`; phone with `type="tel"`,
- no layout shift on load (reserve space or overlay), lightweight image or none,
- text ≥ 16 px in inputs to avoid iOS zoom.

## 8. Accessibility

Keyboard reachable (Tab, Enter, Esc), focus moves into the popup and returns to the trigger on close, `role="dialog"` with `aria-modal` and a labelled title, sufficient contrast, errors in text not colour only, motion respects `prefers-reduced-motion`.

## 9. Frequency and targeting

- Max one marketing popup per session; after dismissal wait 7–30 days.
- Never show to subscribers or to people who just bought.
- Exclude checkout, cart (use a bar instead), legal pages, 404, and the first seconds of a TikTok landing.
- Match the offer to the page: product page → that product's guide or help; blog → content upgrade.
- If several popups exist, write the conflict rule (priority, never two in one visit).

## 10. Copy formulas (FR)

- Headline = benefit with its condition: "-10 % sur votre première commande, dès 30 €".
- Useful: "Le guide de conservation des eaux de labo, en PDF".
- Help: "Vous hésitez entre deux formats ? On vous répond sous 24 h."
- Subhead sets expectations: "1 email par semaine maximum. Désinscription en un clic."
- Button in first person, specific: "Recevoir mon code", "Envoyer le guide", "Être prévenu du réassort".
- Decline: "Non merci", "Plus tard". Neutral, never shaming.
Run copy-editing's AI-tell check on the result.

## 11. Measurement

Track (with consent where required): views, form focus, submissions, closes, conversions of signups into first orders within 30 days, and impact on bounce rate of pages where it shows.
Benchmarks often cited by popup vendors (treat as rough, not guarantees): email popups around 2–5 % of views, click-triggered much higher because self-selected. Judge on orders and list quality, not signups alone.

For a small shop, test one thing at a time (trigger, offer, headline) and run until each version has enough signups to compare; see ab-testing.

## 12. Output format

```
Type :
Objectif :
Déclencheur :
Pages / audience :
Fréquence et exclusions :
Copie : titre / sous-titre / champ(s) / mention consentement / bouton / refus
Mobile : format, taille, fermeture
Conformité : cookies, consentement, urgence (vraie ? source ?)
Mesure :
```
If building it in the React code, follow web-design-guidelines and ui-ux-pro-max, keep the component accessible, and tell the user where to plug in their email platform (no API keys in front-end code).

## Guardrails

- **Novalyx**: RUO only. No popup promising effects, dosing guides, protocols or "résultats". Offers stay on documentation, shipping, lab handling. Include RUO wording where products are shown.
- **Aqualyx**: no medical or injection angle in popup copy.
- **Glykéa**: no health claims or medical advice; no health questions; discreet wording.
- No fake urgency, fake stock, fake social proof, invented discounts.
- Don't connect tools, create accounts or send data anywhere; draft and let the user deploy.

Related skills: lead-magnets, emails, sms-whatsapp, cro, offers, analytics-tracking, ab-testing, copywriting.
