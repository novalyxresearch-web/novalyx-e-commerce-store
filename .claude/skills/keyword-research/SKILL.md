---
name: keyword-research
description: Use when finding what people really type in Google (France, Germany, Netherlands, Belgium) before writing or restructuring a page for Novalyx, Aqualyx or Glykéa — new product page, category, guide, FAQ, ad keywords — or when a page gets no search traffic: discovery of real queries, grouping by intent, product-fit and brand-safety filter, mapping each group to one page of the shop. Free sources only, phone-friendly report.
---

<!-- Adapted from kostja94/marketing-skills, skills `keyword-research`, `keyword-discovery`,
     `keyword-clustering` and `keyword-mapping` (skills/research/*, v1.0–2.3),
     MIT License, Copyright (c) 2025 kostja94 — https://github.com/kostja94/marketing-skills
     Merged into one standalone skill for the founder's React/Vite shops on Vercel (FR/EN/DE/NL),
     with brand guardrails. Credential-manager and sibling-skill references removed. -->

# Keyword research (FR/EU shops)

Goal: know the **exact words** buyers use, decide **which page** answers each need, and never chase queries the brand must not serve. Output is a short decision table, not a 500-row dump.

Related skills: `seo-audit` (technical problems), `programmatic-seo` (page sets at scale), `content-commerce` (guides), `site-architecture` (URLs, hreflang), `copywriting` (writing the page), `paid-ads` (Google Ads keywords), `shop-translation` (DE/NL wording).

## 0. Frame the question (2 minutes)

Write down: brand, product or topic (the seed), market and language (FR first; DE/NL/BE if the shop sells there), the decision to make (new page? rename a product? ad keywords?), and what the shop can actually deliver (in stock, ships where, B2B or consumer). One seed is enough — finish it before starting another.

## 1. Brand-safety filter (apply to every candidate query)

- **Novalyx (research peptides, RUO only):** keep queries about buying for research, purity, COA/analysis, batch, lyophilised powder, storage, lab supplies, supplier in France/EU. **Exclude** queries about dosage, injection, cycles, weight loss results, side effects, "before/after", human use, prescriptions or brand drugs (Ozempic, Mounjaro, Wegovy…). Never build a page to rank for them, even if the volume is big — it creates legal risk and contradicts RUO. Note them as "excluded – RUO".
- **Glykéa (diabetes daily-care supplies):** keep product and practical queries (seringues à insuline 0,3 ml, lingettes alcool, patch capteur, pochette isotherme insuline voyage, prix, livraison). **Exclude** queries asking for medical advice or treatment results; a page may describe the product and its use, never promise a health outcome.
- **Aqualyx (lab waters):** keep technical/purchase queries (eau bactériostatique, eau stérile pour labo, alcool benzylique 0,9 %, fiche technique, acheter). Avoid reconstitution-for-injection how-tos aimed at individuals.
- Competitor brand names: OK to note for research; pages comparing must follow `competitors`.

## 2. Discovery — collect real queries (free sources)

Work on the target market and language, not a translation of French keywords: German and Dutch buyers use their own words — research each language from scratch.

For the seed, build the **base expression family** first (noun, verb, singular/plural, word order: "eau bactériostatique", "eau bacteriostatique 30 ml", "acheter eau bactériostatique"), then expand by:

- **Google autocomplete** (type the seed + a, b, c… / + "prix", "acheter", "France", "pas cher", "avis", "livraison").
- **People Also Ask** and **Recherches associées** at the bottom of the results — copy questions word for word.
- **Google Search Console** of the shop (Performance → Requêtes): real queries already bringing impressions. Best source once the site has traffic.
- **Competitor pages** ranking on page 1: their titles, H1, category names, FAQ questions. Note the URL.
- **Customer language**: contact emails, chatbot questions, TikTok comments, reviews (see `customer-research`).
- **Google Ads Keyword Planner** (free with an Ads account) for rough volume ranges, only if useful — health/peptide terms may show nothing or be restricted; that's fine.

For each query keep: exact wording, source (autocomplete / PAA / GSC / competitor URL / customer), market, date, and **observed** (seen in a source) vs **inferred** (your guess). Stop when new sources bring no new needs.

## 3. Group by intent (clustering)

For each query ask: where does the person start, what do they want to do, what result, what next action? Then group:

- **Same page** — one page fully answers all of them ("seringue insuline 0,3 ml" + "seringues 0,3 ml 30G").
- **Separate page** — different need or different product ("lingettes alcool" vs "pochette isotherme").
- **Modifier, same page** — price, size, "livraison rapide": handle with on-page options/FAQ, not a new URL.
- **Mixed / uncertain** — look at what Google shows on page 1 (shop pages? guides? marketplaces?). If page 1 is all guides, a product page won't rank: plan a guide that links to the product.
- **Excluded** — failed the brand-safety filter or a product the shop doesn't sell.

Shared words alone do not mean same intent.

## 4. Prioritise (lightweight)

Rank groups by: fit with what is sold and in stock › purchase intent (acheter, prix, livraison) › realistic competition (page 1 has small shops/forums = chance; only giants/marketplaces = hard) › effort. Volume is a tiebreaker only. Mark unknown data as unknown, never invent volumes.

## 5. Map each group to one page of the shop

Check what exists first: `ROUTES` and product URLs (`/produit/<id>`) in `src/App.jsx`, the prerendered pages from `scripts/prerender.mjs`, the sitemap.

For each group decide one action:

- **Reuse** — an existing page already answers it (just make sure title/H1 contain the main term).
- **Improve** — right page, missing wording, FAQ question, or section.
- **New page** — only for a distinct need the shop can serve with no adequate page.
- **Merge review** — two pages compete for the same need.
- **Defer** — product not sold yet, or uncertain.

One main query per page; same-page variants go in H1/intro/FAQ naturally, never stuffed. Each language version targets the queries researched in that language (link versions with hreflang — see `site-architecture`).

## 6. Deliverable (short, readable on a phone)

Lead with the main need and the page that should win it. Then one row per group:

| Main query | Variants (same page) | Intent | Page type | Existing URL or proposed | Action | Evidence / gap |
|---|---|---|---|---|---|---|

Then: excluded queries (with reason: RUO / health claim / not sold), open checks, and the 3 first actions. Mark observed vs inferred wording. Do not change the site without the founder's go-ahead; hand writing to `copywriting` and structure to `site-architecture`.
