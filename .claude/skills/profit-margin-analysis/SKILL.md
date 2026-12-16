---
name: profit-margin-analysis
description: Use when working out what Novalyx, Aqualyx or Glykéa really earn per product, per order or per channel (site, B2B, TikTok, creators): landed cost, payment and shipping fees, TVA, ad spend, contribution margin, which products to push, reprice or drop, and what-if scenarios (price +10 %, supplier cost −5 %, free-shipping threshold).
license: MIT. Adapted from finsilabs/awesome-ecommerce-skills (skills/data-analytics/profit-margin-analysis/SKILL.md), © 2026 awesome-ecommerce-skills contributors. Changes - rewritten for custom shops in France/EU (TVA, euros, own payment providers), US platform apps and figures removed, standalone.
---

# Profit Margin Analysis

Find exactly where each brand makes and loses money, by product, order and channel. A product that brings 40 % of revenue may bring only 10 % of profit, or lose money once shipping, payment fees and ads are counted.

## Step 1 — Use one margin waterfall everywhere (prices HT)

Work **hors taxes**: TVA collected is not revenue. Remove it first (price TTC ÷ 1.20 at the standard French rate; check the right rate for each product and destination).

```
Chiffre d'affaires TTC
  − TVA collectée
= CA HT
  − Remises / codes promo
  − Remboursements et retours
= CA net HT

  − Coût de revient produit (landed cost: prix fournisseur + transport entrant + droits de douane + frais de contrôle/étiquetage, par unité)
= Marge brute            → Marge brute % = Marge brute / CA net HT

  − Expédition sortante (coût réel de l'étiquette, pas le prix facturé au client)
  − Emballage (boîte, calage, pochette isotherme pour Glykéa, etc.)
  − Frais de paiement (carte, crypto, PayPal… selon le prestataire réel)
= Marge après logistique

  − Marketing direct attribué (pub, commission créateur, code promo créateur, échantillons)
= Marge sur coûts variables (contribution margin)  → la plus utile pour décider

  − Frais fixes répartis (abonnements, hébergement, stockage, comptable, assurance)
= Résultat opérationnel
```

**Why the contribution margin matters most:** gross margin ignores shipping, fees and ads, which are often the biggest swing factors for a small shop. Contribution margin per order decides whether selling more of a product, or scaling a channel, makes money.

## Step 2 — Get real cost data (never guess)

Ask the person for, or pull from what is connected (payment provider exports, Stripe if connected, supplier invoices, carrier invoices):
- Supplier price per unit + total inbound freight and duties ÷ units received → landed cost per unit. For imported goods, purchase price alone often understates cost substantially.
- Actual label cost per shipment by carrier and zone (from carrier invoices).
- Payment fees as actually charged (read the provider's invoice or fee report; rates differ by card type, region and provider — do not assume US rates).
- Ad spend and creator costs per channel and period.
- Returns/refunds per product.

Keep the data in a spreadsheet (one row per product, one sheet per month) and compute with formulas or code, not mental math. Mark every number you estimated as **estimation** until confirmed.

## Step 3 — Analyse by dimension

- **By product/SKU:** sort by contribution margin % ascending to find the weakest; always show euros of profit next to the %.
- **By order:** a high-margin product sold alone with free shipping can lose money; compute margin per average order, and per order size.
- **By channel:** site direct vs B2B (pharmacies, labs, distributors) vs creator codes vs ads. Compare contribution margin, not gross margin.
- **By brand:** keep Novalyx, Aqualyx and Glykéa separate; shared costs are split on a stated rule (e.g. share of orders).

## Step 4 — Read the results

Tier products:
- **Stars** — high margin, high volume → protect, keep in stock, feature first.
- **Workhorses** — lower margin, high volume → negotiate supplier cost, cheaper packaging or carrier, fewer returns.
- **Niche** — high margin, low volume → targeted promotion; can afford a higher acquisition cost.
- **Dogs** — low margin, low volume → raise price, bundle, or drop.

Any product or channel with **negative contribution margin** is flagged at once: every sale loses money.

Industry benchmarks vary widely and published ones are mostly US; use them only as a rough sanity check, and say so. The person's own trend over months matters more.

## Step 5 — What-if scenarios (make it actionable)

Model, with the person's own numbers:
- price +5 % / +10 % (and the volume drop that would cancel the gain);
- supplier cost −5 %;
- shipping cost ±1 € per order, or a different free-shipping threshold;
- a creator code at X % discount + Y % commission;
- a bundle vs single units.

Present each as: new margin per order, new monthly profit at current volume, break-even volume change.

## Rules

- Never present an estimated figure as real; list assumptions under every table.
- Price changes must stay honest: no fake "before" prices (French rule: the reference price for a discount is the lowest price of the last 30 days), no fake scarcity.
- Do not cut costs in ways that break product safety, sterility, cold chain (Glykéa cooling items) or legal labelling.
- Margin figures are business data: keep them in the person's files, not in public pages.
