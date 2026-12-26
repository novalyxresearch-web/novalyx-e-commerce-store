---
name: invoices-bookkeeping
description: Use when a Novalyx, Aqualyx or Glykéa customer asks for an invoice (facture), when setting up invoicing for card, Bitcoin or bank-transfer orders, when a refund needs a credit note (avoir), or when keeping the micro-entrepreneur books (livre des recettes, registre des achats) from Stripe, BTCPay and bank exports: French mandatory mentions (EI, SIRET, "TVA non applicable, art. 293 B du CGI"), sequential numbering, 10-year keeping, the 2026–2027 e-invoicing reform. B2B terms and intra-EU VAT details are in b2b-wholesale; VAT thresholds in vat-eu-sales.
---

<!-- Adapted from "invoice-generation-automation" in finsilabs/awesome-ecommerce-skills (MIT licence, https://github.com/finsilabs/awesome-ecommerce-skills).
Rewritten for a French micro-entrepreneur (entrepreneur individuel, franchise en base de TVA) selling B2C through a custom React/Vite shop on Vercel with Stripe Checkout, BTCPay and optional bank transfer; Shopify/WooCommerce/BigCommerce apps, PDFMonkey/Docspring API calls and US/QuickBooks parts removed; French invoice mentions, credit notes, micro-entrepreneur books and the e-invoicing calendar added. Works standalone. Not legal or tax advice: for an unusual case, tell the user to confirm with his accountant or the SIE. -->

# Invoices and books for a French micro-entrepreneur shop

## When an invoice is required
- **Professional buyer** (lab, pharmacy, company, university): always, at the sale. Use the full B2B mentions in `b2b-wholesale` (payment terms, late penalties, 40 € indemnity, buyer SIREN).
- **Private customer in France**: not compulsory for a sale of goods, but must be issued if the customer asks. Answer within a day.
- **Private customer in another EU country**: while under the 10 000 € EU distance-selling threshold the sale stays French and the rules above apply; above it, see `vat-eu-sales` and confirm with the accountant (invoice duties change).
- A refund (full or partial) after an invoice was issued → **credit note (avoir)**. Never edit or delete an issued invoice.

## Mandatory mentions on every invoice
1. "Facture" + unique number in a continuous chronological series (e.g. `NR-2026-0042`). Several series are allowed (one prefix per brand: NR, AQ, GK) if each is continuous with no gaps.
2. Issue date, and date of sale/delivery if different.
3. Seller: legal name of the entrepreneur followed or preceded by **"EI"** or "Entrepreneur individuel", trading name (Novalyx Research / Aqualyx Lab Solutions / Glykéa) as a complement, address, **SIREN or SIRET**, RCS number if registered there.
4. Buyer: name and billing address (delivery address if different).
5. Each line: precise description (real product name, size, lot number if useful), quantity, unit price, line total. Novalyx lines say what the product is plus "usage recherche en laboratoire uniquement"; never a vague or different description.
6. Discounts (promo code, Bitcoin −5 %) shown as a line, shipping as a line.
7. Total to pay, and **"TVA non applicable, art. 293 B du CGI"** while in franchise en base. The day VAT starts, switch to HT / rate / VAT / TTC on every line (see `vat-eu-sales`).
8. Payment method and "Payée le [date]" for an order already paid.

Credit note: "Avoir" + its own number in the series, reference and date of the original invoice, refunded lines and amount (negative), same seller/buyer mentions.

## How to produce them with this shop
The shop's order email (api/_mail.mjs) is a confirmation, **not an invoice**: it has no invoice number nor seller SIRET/EI mention. Options, simplest first:
1. **Invoicing tool on the phone** (a French tool that numbers invoices automatically, stores them 10 years and is connected to a plateforme agréée for the 2027 reform). Create the invoice from the order email on request. Best while volume is low, and works the same for card, Bitcoin and transfer orders, in one series per brand.
2. **Stripe-generated invoices** for card orders (Checkout `invoice_creation`, paid Stripe feature): fine for card only, but Bitcoin/transfer orders would then need another series and the 293 B / EI mentions must be added in Stripe's invoice settings. Avoid mixing series by accident.
3. **Own generator in code** only when volume justifies it: the number must come from a persistent atomic counter (database or KV), never from `Date.now()` or an order id, because Vercel functions keep no state; store the PDF immutably; same mentions as above. Propose this as a plan and wait for the user's go-ahead before touching src/ or api/.

Offer on the site (FAQ or order email) a plain line such as "Besoin d'une facture ? Répondez à ce mail." so customers know how to ask.

## Micro-entrepreneur books
- **Livre des recettes**: chronological list of every payment received: date, customer (or "vente au détail" daily total for small private sales), amount, payment method (carte/Stripe, Bitcoin/BTCPay in euros at the invoice amount, virement), invoice or order reference. Build it monthly from the Stripe payout report, the BTCPay Settled export and the bank statement; refunds appear as negative lines on their date.
- **Registre des achats** (sales of goods activity): date, supplier, amount, payment method, supplier invoice reference; includes stock purchases, lab analyses, packaging.
- Keep invoices, credit notes, supplier invoices and both registers **10 years** (export PDF/CSV to a cloud folder each month).
- The turnover declared to URSSAF is the money actually received in the period (encaissements), net of refunds made in that period. Cross-check with `cash-flow-forecasting` dates.

## E-invoicing reform (check dates on impots.gouv.fr before quoting them)
- From **1 Sept 2026**: every company, micro included, must be able to **receive** e-invoices via a plateforme agréée (pick one now, often included in the invoicing tool).
- From **1 Sept 2027**: micro and small companies must **issue** B2B invoices electronically and transmit **e-reporting** for B2C and foreign sales. Choosing an invoicing tool already connected to a plateforme agréée avoids a second migration.

## Checks before sending any invoice
- Number follows the previous one in that series, no gap, no duplicate.
- Amounts equal what was actually paid (promo, Bitcoin discount, shipping) and match the order email.
- 293 B mention present (or VAT lines if VAT applies), and the same VAT status as the CGV and site.
- EI mention and SIRET present; trading name correct for the brand.
- Never backdate, never issue an invoice for a sale that did not happen, never change a product description to suit the buyer.

Reply in French: what is required in his case, a filled-in invoice or credit-note model when asked, the monthly bookkeeping routine in a few steps, and the points to confirm with the accountant.
