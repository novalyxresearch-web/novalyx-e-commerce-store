---
name: vat-eu-sales
description: Use when a question touches VAT (TVA) on Novalyx, Aqualyx or Glykéa consumer sales: the micro-entrepreneur VAT exemption (franchise en base, art. 293 B) and its thresholds, what happens when sales to other EU countries (Germany, Netherlands…) pass 10 000 €, the OSS one-stop shop, showing prices TTC once VAT applies, VAT rates per product, Stripe Tax, credit notes on refunds, exports outside the EU. B2B and intra-EU company sales are in b2b-wholesale.
---

# VAT on consumer sales (France → EU)

Adapted from `tax-calculation` in finsilabs/awesome-ecommerce-skills (MIT licence). Rewritten for a French micro-entrepreneur selling to consumers through a custom React/Vite shop on Vercel with Stripe Checkout, BTCPay and bank transfer: US sales-tax, TaxJar/Avalara and Shopify/WooCommerce parts removed; French franchise en base, EU distance-selling and OSS rules added. Works standalone.

Not tax advice. Thresholds and rates change every finance law: before acting on a number, check impots.gouv.fr (or the EU "VAT e-commerce" pages) for the current year, and tell the user to confirm with his accountant when money is at stake.

## Where the shop stands today
- The CGV (in `src/App.jsx`, section on prices, also in the DE/NL dictionaries) say: prices in EUR, **"TVA non applicable, art. 293 B du CGI"** (micro-entrepreneur, franchise en base). No VAT is added in `api/checkout.mjs`.
- So the shop charges no VAT. That stays valid only while **both** conditions below hold. Check them before any growth plan, new country or big campaign.

## Step 1 — Is the franchise en base still valid?
1. **French turnover threshold.** The franchise applies while yearly turnover stays under the threshold for sales of goods (85 000 € base / 93 500 € upper threshold in 2025; a lower single threshold was voted in 2025 then suspended — check the figure in force this year). Above the base threshold two years running, or above the upper threshold in one year, VAT becomes due (since 2025, from the day the upper threshold is passed). Ask the user for his turnover since 1 January and the previous year's figure; compare.
2. **EU distance-selling threshold: 10 000 € per year, all EU countries combined.** This is the trap for a shop that sells in Germany, the Netherlands, Belgium… Count every consumer sale shipped from France to another EU country (goods + shipping billed). While the total stays ≤ 10 000 € (this year and last year), French rules apply → still "TVA non applicable". Once it passes 10 000 €, **every** following EU consumer sale is taxed at the **buyer's country rate**, franchise or not.
3. Since 1 January 2025 an EU small-business scheme (directive 2020/285) can let a small seller stay exempt in other EU countries under conditions (EU-wide turnover ≤ 100 000 €, prior notification, special VAT number with "EX" suffix). It needs paperwork before selling; mention it, don't assume it.

Report the result as: "Franchise OK / proche du seuil (x % du seuil) / dépassée", with the figures used.

## Step 2 — When VAT applies (franchise lost or EU threshold passed)
- **Get a VAT number** (intra-community number) through the professional space on impots.gouv.fr, and from then on declare VAT (CA3 or CA12 depending on regime).
- **OSS (guichet unique, "One-Stop Shop")**: register on impots.gouv.fr to declare and pay other EU countries' VAT on consumer sales in one quarterly French return, instead of registering in each country. Keep per-country records 10 years.
- **Rate by destination** for EU consumer sales above the 10 000 € threshold: German rate for a German buyer, Dutch rate for a Dutch buyer, etc. Look the rate up on the EU's official rates database (TEDB) for the product category, never from memory.
- **French rates** (for French buyers, and EU buyers while under 10 000 €):
  - Research peptides (Novalyx), bacteriostatic and lab waters (Aqualyx): normal rate 20 %.
  - Glykéa: some equipment specific to diabetic people may fall under the 5.5 % reduced rate (list of appliances in the CGI annexes). Alcohol wipes, pouches and patches may not. Classify **product by product with the accountant**; if in doubt, a written ruling (rescrit fiscal) secures it. Never pick the lower rate by guess.
- **Prices to consumers are shown TTC** (VAT included) everywhere: product page, cart, Stripe page, emails, invoices showing HT, VAT rate, VAT amount, TTC. Remove the "293 B" mention from CGV, invoices, emails and the DE/NL/EN texts the same day VAT starts.
- **Price strategy when VAT starts**: either keep the same TTC prices (margin drops by the VAT share — compute it with profit-margin-analysis) or raise prices. Any visible "price drop" afterwards must respect the 30-day reference price rule (promo-codes).

## Step 3 — Making the shop compute it (custom stack)
Only once VAT is due, and only after the user agrees:
- **Single source of truth in `api/checkout.mjs`**: a table `VAT_RATES = { FR: { std: 0.20 }, DE: {...}, NL: {...} }` per product category, chosen from the **shipping country**, with the EU-threshold switch (`EU_OSS_ACTIVE`). The front (`src/App.jsx`) shows the same TTC computed from the same rules; keep a comment "⚠ identique à api/checkout.mjs" on both sides, as for PROMOS.
- **Stripe Checkout**: either send TTC line prices (simplest for a fixed-price shop, VAT computed for the invoice), or enable Stripe Tax (`automatic_tax: { enabled: true }`, prices set as tax-inclusive, product tax codes, registrations entered in the Stripe dashboard). Stripe Tax has a fee per transaction; worth it only with many countries.
- **BTCPay and bank transfer**: the same TTC total as card. The Bitcoin discount applies to the TTC price; VAT is due on the price actually paid.
- **Invoices**: sequential number, seller identity and VAT number, date, lines with HT / rate / VAT / TTC, buyer country. For a refund or a partial refund, issue a **credit note (avoir)** referencing the invoice; never edit the old invoice. For an OSS sale, VAT of the buyer's country appears.
- If a VAT service is unreachable, never apply a made-up fallback rate; block and alert instead.

## Step 4 — Outside the EU
- Switzerland, UK, US…: export of goods, no French VAT (art. 262 I CGI) with proof of export (carrier tracking/customs data). The buyer may pay import VAT and duties on delivery: say so on the shipping page to avoid refused parcels. Check the product is allowed in the destination country before opening it (Novalyx peptides in particular).

## Checks to run on the shop
- CGV, FAQ, emails, invoices and every language say the same VAT status (all "293 B" or all TTC with rates), never a mix.
- Prices shown = prices charged by `api/checkout.mjs`, for every country option.
- No page says "TTC" while the franchise applies (no VAT is collected), and none says "TVA non applicable" once VAT is due.
- Year-to-date EU consumer sales vs 10 000 € and French turnover vs the franchise threshold: give the percentage and warn at 80 %.

## Brand guardrails
- Novalyx: research use only. VAT classification never relies on a medical or therapeutic status.
- Glykéa: a reduced rate for diabetic equipment is a tax category, not a health claim; don't advertise it as "produit médical remboursé" or similar.
