---
name: brand-protection
description: Use when someone copies or impersonates Novalyx, Aqualyx or Glykéa (fake shop or clone site, look-alike domain, fake TikTok/Instagram/Telegram account selling "Novalyx", stolen product photos or COA reports, a customer who paid on another site and asks where his order is), or to set up a light weekly watch and prevention (official-site notice, defensive domains, trademark). Evidence kit, French/EU reporting channels in priority order, takedown templates, support reply, monitoring routine. No paid brand-protection vendor needed.
---

<!--
Source: kostja94/marketing-skills — skills/strategies/brand/brand-protection and
skills/strategies/brand/brand-monitoring (MIT licence, © 2025 kostja94). Merged and rewritten for a solo
French founder with three brands on custom React/Vite shops (Vercel): US-only channels (FTC, IC3) replaced
by French/EU ones (Pharos, SignalConso, cybermalveillance.gouv.fr, INPI/EUIPO), paid vendors made optional,
brand guardrails added (RUO for Novalyx, no health claims for Glykéa), shop-specific prevention points
(src/App.jsx footer/FAQ, /verifier-un-vendeur guide, COA history). Standalone: no reference files needed.
Not legal advice: a formal notice (mise en demeure) or a lawsuit goes through a lawyer.
-->

# Brand protection (Novalyx · Aqualyx · Glykéa)

Why it matters here: in research peptides, clone shops are common. A fake "Novalyx" site that reuses the
real Janoshik reports takes money from buyers who then write to the real contact@ address, files
chargebacks, or posts "Novalyx is a scam". For Glykéa (diabetes supplies) a fake shop can sell unsafe or
expired syringes under the brand name. Acting fast matters more than acting perfectly.

## 1. First 30 minutes when a copy is found

1. **Do not contact the impersonator first** and do not post publicly naming him yet (risk of the site
   moving, and of defamation if you are wrong). Collect evidence first.
2. **Evidence kit** (all from the phone is fine):
   | Item | How |
   |---|---|
   | Full URLs | Home, product pages, checkout, "about", every page that copies you |
   | Screenshots with date/time visible | Home, logo, product photos, COA pages, payment page, contact |
   | Copied elements | Side by side: your photo / COA PDF / text vs theirs (note the COA batch number and Janoshik key they show) |
   | Domain owner | lookup.icann.org → registrar, creation date (a domain created last week is a strong signal) |
   | Hosting | Name server / IP lookup (ipinfo.io). Behind Cloudflare → report to Cloudflare *and* find the origin host |
   | Payment | Which methods they accept (card processor, crypto address, bank transfer IBAN, PayPal) |
   | Victims | Any customer message showing payment on that site (keep it, ask permission before forwarding it) |
   Save everything in one dated folder (Google Drive / phone files). Use a free web archive
   (web.archive.org "Save page now") for key pages so the proof survives if the site changes.
3. **Check it is really a copy**: a competitor with a similar name but its own products, photos and
   reports is not impersonation — that is a trademark question for a lawyer (section 5), not a takedown.

## 2. Report — in parallel, not one after the other

| Priority | Channel | Use when | Notes |
|---|---|---|---|
| 1 | **Registrar abuse form** (from the ICANN lookup) | Any fake site / look-alike domain | Give URLs, what is copied, and that buyers are being defrauded |
| 1 | **Hosting / CDN abuse** (Cloudflare: abuse.cloudflare.com → "Phishing & Malware"; Vercel, Netlify, Hostinger have abuse forms) | Site copies your content or takes payments | Use the online form; plain emails are often ignored |
| 1 | **Google Safe Browsing** — safebrowsing.google.com/safebrowsing/report_phish/ | Site pretends to be you and takes payments | Gets a red warning in Chrome/Firefox/Safari |
| 1 | **Pharos** — internet-signalement.gouv.fr | Online fraud aimed at people in France | Official French police platform |
| 2 | **SignalConso** — signal.conso.gouv.fr | Fake shop selling to French consumers | DGCCRF; also lets victims report |
| 2 | **Payment side** | Card: report the merchant to the processor's abuse/fraud team (e.g. Stripe "report a merchant"). Crypto: you cannot reverse it — note the address in the evidence. IBAN: tell the victim to contact their bank immediately | Tell victims to dispute card payments with their own bank |
| 2 | **Copyright takedown (photos, texts, COA PDFs you paid for)** | Your images or texts are reused | Send to the host; for search results use Google's "Legal removal" form and Bing's content removal form |
| 2 | **Social platform impersonation form** (TikTok, Instagram, Facebook, Telegram, X) | Fake account using the brand name/logo | Each platform has an "impersonation" or "intellectual property" report; prove you own the official account and site |
| 3 | **Google Ads / Microsoft Ads trademark complaint** | An impersonator bids on your brand name | Needs a registered trademark (section 5) |
| 3 | **cybermalveillance.gouv.fr** | Need help or a lawyer/expert referral | Free victim assistance |

Report content, every time: full URLs, one sentence "this site impersonates [brand], official site
[domain], operated by [EI name], SIRET [n°]", what is copied, evidence links. Keep a log line per report
(date, channel, ticket number) and re-check the site every 2–3 days.

### Takedown message template (FR, adapt per channel)

> Objet : Usurpation d'identité de marque et fraude — [domaine du faux site]
>
> Bonjour,
> Le site [URL] se fait passer pour [Novalyx Research / Aqualyx Lab Solutions / Glykéa], dont le seul site
> officiel est [domaine officiel], exploité par [nom de l'EI], SIRET [n°]. Il reprend notre nom, notre logo,
> nos photos et nos rapports d'analyse (preuves jointes : captures datées, liens d'archive) et encaisse des
> paiements de clients qui pensent commander chez nous. Nous vous demandons de suspendre ce site / ce domaine
> conformément à votre politique d'abus.
> [Nom], [e-mail officiel]

English version: same structure ("impersonates", "only official site is", "please suspend under your
abuse policy").

## 3. Customer who paid on a fake site

Signs: an order you cannot find in Stripe/BTCPay by orderId or e-mail, a payment method you don't
offer, a price you never had, or a Telegram/WhatsApp "seller".

Reply (FR):
> Bonjour [prénom], merci de nous avoir prévenus et désolés de ce qui vous arrive. Nous ne trouvons aucune
> commande à votre nom ou e-mail sur [domaine officiel], qui est notre seul site. Pouvez-vous nous envoyer
> l'adresse du site ou du compte où vous avez payé, et une capture du paiement ? Si vous avez payé par
> carte, contactez tout de suite votre banque pour contester l'opération ; vous pouvez aussi signaler le site
> sur internet-signalement.gouv.fr. Nous signalons ce site de notre côté. Nous ne pouvons malheureusement pas
> livrer une commande passée ailleurs.

Rules: never promise a refund or a free shipment for a payment you did not receive; stay kind (they are a
victim, and a future customer); never ask for card numbers; ask permission before using their message as
evidence. Log it in the fraud notes (see fraud-chargebacks and customer-support skills).

## 4. Prevention (do once, then keep up)

**On each shop (src/App.jsx — propose the change to the founder, don't push legal or layout changes
without his OK):**
- Footer line: "Site officiel : [domaine] — nous ne vendons ni sur Telegram, ni sur WhatsApp, ni sur
  marketplace" (only if true; list the channels you *do* use).
- FAQ entry "Comment vérifier que je suis sur le site officiel ?" → the official domain, official social
  handles, official e-mail domain, and "aucun autre site n'est lié à nous". Translate FR/EN/DE/NL (see
  shop-translation).
- Novalyx: the `/verifier-un-vendeur` guide and the COA page already teach buyers to verify reports on
  janoshik.com/verify. Keep every report's batch number + key listed in `COA_HISTORY`, so a clone showing
  a report you never published (or one batch for every product) is easy to spot.
- Order confirmation e-mail (api/_mail.mjs): sent from the official domain only, never asks the buyer to
  pay again or by another method.
- Watermark-light product photos (small brand mark in a corner) — deters lazy copy-paste, never hides
  the real product.

**Domains**: register the obvious look-alikes you can afford (brand with/without hyphen, .fr/.com/.eu,
common typo) and redirect them to the main site; never put a second site on them. Set auto-renew on the
main domains — an expired domain is the easiest impersonation of all.

**Accounts**: reserve the brand handle on TikTok, Instagram, YouTube, X and Telegram even if unused (a
placeholder bio pointing to the official site). 2FA on all (see secure-checkout).

**Trademark** (biggest lever for ads, marketplaces and social takedowns): check and file at INPI (France)
or EUIPO (EU) in the right classes. For Novalyx, the class choice must reflect research chemicals /
laboratory products, not medicines — ask an IP lawyer or INPI's free "rendez-vous" before filing. Until a
mark is registered, platform trademark forms will usually refuse; copyright (your own photos and texts)
and impersonation forms still work.

## 5. Legal escalation (lawyer, not Claude)

Go to a lawyer when: the copier is an identifiable company, a takedown was refused, losses are real, or
someone uses a confusingly similar name with their own products. Options he may propose: formal notice
(mise en demeure), action for trademark infringement (contrefaçon) or unfair competition (concurrence
déloyale / parasitisme), complaint (plainte) for fraud (escroquerie). Bring the evidence kit and the
report log.

## 6. Weekly watch (10 minutes, phone)

| What | How | Frequency |
|---|---|---|
| Search engines | Google and Bing: `"Novalyx"`, `"Novalyx Research"`, `"novalyx peptide"`, `"Aqualyx Lab"`, `"Glykéa"`, plus each brand + "avis", "arnaque", "telegram" | Weekly |
| Alerts | Google Alerts on each brand name (free, e-mail digest) | Continuous |
| Look-alike domains | Search the brand name in a domain search (e.g. registrar search) for new .com/.shop/.store variants | Monthly |
| Social | Search the brand on TikTok, Instagram, Telegram, X | Weekly |
| Images | Google Lens / reverse image search on the 3 main product photos and the COA image | Monthly |
| Marketplaces | Amazon, eBay, Leboncoin, Vinted for the brand name (Glykéa/Aqualyx) | Monthly |

Anything found → section 1. Nothing found → one line in the log "rien trouvé". Don't pay for a vendor
(BrandShield etc.) unless incidents repeat every month.

## 7. Guardrails

- Never accuse a named person or company publicly before the platform or a lawyer confirms; describe the
  fake site, not the person.
- Never create counter-content that makes health claims, dosing advice or "our product is safer for
  humans" (Novalyx stays RUO; Glykéa makes no health claims). The defence is: official domain, verifiable
  batch reports, identifiable company.
- Never copy or reuse the impersonator's customer data you may come across.
- Official-site notices must be true: don't claim a registered trademark (® ) before registration — use
  nothing, or ™ only if the lawyer agrees.

## Output format

1. Evidence kit checklist filled for the case
2. Reports to file today (channel, link, message ready to paste)
3. Support reply for affected customers
4. Prevention tasks (site text proposals with file/location, domains, accounts, trademark)
5. Follow-up dates in the report log
