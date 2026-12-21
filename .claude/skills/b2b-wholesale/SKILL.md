---
name: b2b-wholesale
description: Use when selling to professionals for Novalyx, Aqualyx or Glykéa (labs, universities, pharmacies, clinics, distributors, resellers): pro accounts and approval, wholesale prices and kits, quotes (devis), payment terms under French law, compliant invoices, intra-EU VAT, the 2026–2027 e-invoicing reform, and checking that Novalyx buyers are real research buyers.
---

# B2B & wholesale

Adapted from `b2b-commerce` in finsilabs/awesome-ecommerce-skills (MIT licence). Rewritten for a French company selling through a custom React/Vite shop on Vercel (no Shopify Plus/WooCommerce B2B apps): French payment-term law, invoice mentions, intra-EU VAT, the e-invoicing reform and research-use-only buyer checks added. Works standalone. Not legal or tax advice: for an unusual case, tell the user to confirm with his accountant.

## Step 1 — Know the current setup
Read `src/App.jsx` and `api/checkout.mjs` and summarise in a few lines:
- Wholesale mode: `WS` (the Novalyx site currently sells only kits of `KIT_SIZE` = 10 vials), the `WHOLESALE` price table, and the same prices in `PRICES` in `api/checkout.mjs` (must stay identical; the server recalculates every total).
- Payment methods (Stripe, BTCPay, bank transfer), shipping zones (`ZONE_RATE`), promo codes.
- What happens today for a lab asking for a quote, a PO number or an invoice.

## Step 2 — Pro accounts: who can buy at wholesale
Collect before approving: company name, SIREN/SIRET (or foreign registration number), intra-EU VAT number, billing and delivery address, contact person and professional email, activity.
- Check the VAT number on the EU VIES service and the company on annuaire-entreprises.data.gouv.fr (or the national registry).
- Approve by hand at first. Wholesale prices and pro terms are decided **on the server** for approved accounts only, never from something the browser sends.

**Novalyx (RUO) extra checks** — sell only to buyers with a credible research purpose:
- Organisation type (lab, university, CRO, research company), institutional email domain when possible, and a short description of the research use.
- A signed or ticked declaration: research use only, not for human or veterinary use, not for resale to individuals.
- Refuse or stop: buyers asking about dosing, injection, personal use or "results"; resellers to the public; shipping to a private home with no organisation behind it for large volumes; destinations where the product is controlled. Keep a short note of why an account was approved or refused.

**Glykéa**: pharmacies, clinics, associations, distributors — no medical claims in pro material either. **Aqualyx**: labs and distributors; same no-human-use wording.

## Step 3 — Prices, kits and quotes (devis)
- Keep a simple grid: retail, pro (e.g. −15 to −30 %), volume tiers, MOQ per order. Check margin first with `profit-margin-analysis` (shipping, testing, payment fees).
- In France, sale conditions (CGV) must be given to any pro who asks for them; a pro price grid can differ by category of buyer if the criteria are objective.
- **Devis**: number, date, validity (e.g. 30 days), items, unit price HT, discounts, shipping, VAT, total TTC, payment terms, delivery lead time, CGV reference. Accepted when the buyer signs or sends a matching purchase order (bon de commande / PO number). Keep any price change on a quote traceable.

## Step 4 — Payment terms (France)
- Default for new accounts: payment before shipping (card, transfer). Offer deferred payment only after a few paid orders or for public institutions.
- Legal maximum between companies (Code de commerce **L441-10**): 60 days from invoice date, or 45 days end of month if agreed in the contract; if nothing is agreed, 30 days after receipt of goods. Public buyers (universities, hospitals): 30 days.
- Late payment: penalties at the rate stated in the CGV (at least 3 × the legal interest rate) and the fixed **40 €** recovery indemnity per invoice must be stated on the invoice and CGV.
- Track open invoices and send a reminder at due date, then 7 and 15 days after.

## Step 5 — Compliant invoices
Every B2B invoice shows: unique sequential number, issue date, seller name, address, SIREN, legal form and capital (if a company), RCS city, seller VAT number, buyer name and billing address (and delivery address if different), buyer VAT number for intra-EU, the buyer's PO number if given, date of sale/delivery, each line (description, quantity, unit price HT, VAT rate), discounts, total HT, VAT amount, total TTC, payment due date, payment terms and early-payment discount (or "pas d'escompte"), late-penalty rate and the 40 € indemnity. Since the 2026 reform rules, also the buyer's SIREN, the type of operation (goods / services / both) and whether VAT is paid on debits if applicable.
Keep invoices 10 years (accounting rule).

## Step 6 — VAT on cross-border B2B
- **France → France pro**: French VAT normal rate.
- **France → EU company with a valid VAT number (checked on VIES)**: intra-EU supply, invoice HT with the mention "Exonération de TVA, article 262 ter I du CGI" (autoliquidation by the buyer); keep proof of transport to the other country; declare it on the CA3 and the état récapitulatif / DEB (now "déclaration européenne de services/biens" as required). No valid VAT number → charge French VAT.
- **Outside the EU**: export exempt from French VAT (article 262 I du CGI) with customs export proof; the buyer pays import duties/VAT. Check the product is allowed in the destination country.
- Say when the case should go to the accountant (mixed shipments, consignment stock, marketplaces).

## Step 7 — E-invoicing reform (France)
- From **1 September 2026** every French company must be able to **receive** electronic invoices through a registered platform (plateforme agréée); large and mid-size companies must also issue them.
- SMEs and micro-companies must **issue** e-invoices for domestic B2B sales from **1 September 2027**, and send e-reporting for B2C and foreign sales.
- Practical step: choose a plateforme agréée (often via the accounting or invoicing tool), check the invoice data above is complete, and plan the switch before September 2027. Verify current dates on impots.gouv.fr before giving a deadline, as they have moved before.

## Step 8 — Build it in the shop (only what is needed)
Start simple: a "Demande de devis / compte pro" form (honeypot + rate limit, see `bot-protection`), manual approval, quotes and invoices from an invoicing tool, payment by transfer or Stripe link. Only add pro logins and per-account prices in code when volume justifies it, and then:
- Prices and approval checked server-side in `api/checkout.mjs`; one account must never see another account's prices.
- Credit limit checked and updated in the same step as order creation.
- Only commit/push when the user asks.

## Output
Reply in French: current B2B setup in 5 lines, what to add first (account form, checks, price grid, devis/invoice template, terms), filled-in templates when asked (devis, CGV pro clauses, invoice mentions, RUO declaration), and the points to confirm with the accountant.
