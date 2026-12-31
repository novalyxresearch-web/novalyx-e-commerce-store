---
name: eeat-signals
description: Use when checking or improving how trustworthy the Novalyx, Aqualyx or Glykéa sites look to Google and to buyers (E-E-A-T: experience, expertise, authority, trust) — guides, product pages, "à propos", analysis reports, author and review lines, sources, dates — especially because peptides and diabetes supplies are "Your Money or Your Life" topics where Google is strictest. Real proof only: no invented authors, credentials, tests or reviews, no health claims.
---

<!--
Source: kostja94/marketing-skills — skills/seo/content/eeat-signals (MIT licence, © 2025 kostja94).
Rewritten for a solo French founder with three custom React/Vite shops on Vercel (src/App.jsx,
scripts/prerender.mjs JSON-LD): US FTC review rule replaced by French/EU rules (Code de la consommation
L121-2/L121-4 practices, L111-7-2 review notice), shop-specific proof sources (Janoshik COA_HISTORY,
CE marking/supplier documents, SIRET/legal notice), brand guardrails (RUO for Novalyx, no health or
dosage claims, no health claims for Glykéa). Links to Pagina/Bricks/other repo skills removed.
Standalone: no reference files needed.
-->

# E-E-A-T trust signals (Novalyx · Aqualyx · Glykéa)

E-E-A-T is how Google's quality raters judge whether a page deserves trust; **Trust** is the core. It is
not one ranking score, but pages on health-adjacent topics (diabetes care, peptides, sterile waters) are
"YMYL" and get the strictest look. The same signals also convince a buyer to pay a small unknown shop.

The rule that beats every trick: **show real, checkable proof; never invent any.**

## 1. What counts as proof, per brand

| Pillar | Novalyx (research peptides, RUO) | Aqualyx (bacteriostatic / lab waters) | Glykéa (diabetes daily-care supplies) |
|---|---|---|---|
| **Experience** (real first-hand) | Real photos of the vials and kit you ship; batch number visible; dated receipt of each lot | Real photos of bottles, caps, labels, lot and expiry date | Real photos of the products in hand, packaging, sizes compared; how you pack them |
| **Expertise** | Exact chemistry facts (sequence, CAS, molecular weight) checked against a primary source; a "how to read a COA" guide that is accurate | Composition, standard met (e.g. USP/Ph. Eur. grade only if the supplier document says so), sterility claims only as documented | Product specs from the CE / supplier documents (gauge, length, volume, material); no advice on treatment |
| **Authority** | Independent lab (Janoshik) reports verifiable with a key; links from labs, universities, press | Supplier certificates of analysis; pro/B2B customers who agree to be named | Pharmacy or association partners who agree to be named; press mentions |
| **Trust** | Full legal notice, SIRET, address, e-mail on own domain, CGV, 14-day withdrawal stated correctly, RUO notice, secure payment | Same | Same + clear statement that the shop gives no medical advice |

Where proof lives in the Novalyx code: `COA_HISTORY` (batch, Janoshik task + key, purity, measured mg,
date) in src/App.jsx, the analyses page, `/lire-un-coa` and `/verifier-un-vendeur` guides, CONFIG
(SIRET, address, e-mail), and the Article JSON-LD in scripts/prerender.mjs.

## 2. Audit checklist (page by page)

For each important page (home, top products, guides, à propos/mentions légales, analyses):

1. **Who is behind it?** Business name, legal form (EI), SIRET, address and contact reachable in one
   tap from the page (footer). A phone number is expected by French law for sellers — flag if missing.
2. **Who wrote it, when?** Guides show a real byline (the founder by name, or "Équipe Novalyx Research"
   as Organization — never a made-up "Dr." persona), a publication date and a "mis à jour le" date that
   change only when the content really changes. JSON-LD `datePublished` / `dateModified` must match the
   visible dates; don't set `dateModified` to the build date if nothing changed.
3. **Is each factual claim sourced?** Chemistry, regulatory status ("autorisé / non autorisé comme
   médicament"), standards: link a primary source (EMA, FDA, ANSM, PubChem, the lab report, the
   supplier's certificate). Add the "vérifié le [mois année]" date for statuses that change.
4. **Is the experience real?** Photos are of the actual product shipped, not stock or AI renders
   presented as the product. Numbers (purity, mg) come from a report that is linked.
5. **Are limits stated?** Novalyx: "réservé à la recherche en laboratoire, pas pour usage humain ou
   vétérinaire", no dose, protocol, or effect promise anywhere (pages, alt texts, meta descriptions, chatbot).
   Glykéa: no "soigne", "régule la glycémie", "prévient les complications"; describe the product, not a
   health outcome. Aqualyx: no claim of use for injection in humans unless the product is legally a
   medical product with the documents to prove it.
6. **Reviews**: only genuine buyers, all shown (no filtering out negatives), with the French notice
   saying whether and how they are checked (L111-7-2). No invented testimonials, no staff/friends reviews
   without disclosure, no reward conditioned on a positive review (see product-reviews).
7. **Consistency**: the same facts (delays, withdrawal 14 days, prices, company identity) on every page
   and in FR/EN/DE/NL (see shop-translation). Contradictions are a trust signal too — a bad one.
8. **Mobile**: byline, date and sources visible on a phone without opening a menu.

## 3. Fixes that usually pay off most

1. A short real **"Qui sommes-nous"** block: who runs the shop (first name is enough if he prefers),
   where it ships from, how batches are chosen and tested, how to reach a human. No invented team.
2. **Proof next to the claim**: purity figure → link to that batch's report and the lab's verify page;
   "CE" → name of the standard / notified body if any, from the real document.
3. **Byline + dates on guides**, Organization as author in JSON-LD if no named person wants to appear.
4. **Sources section** at the end of each guide (3–6 primary links).
5. **Policy pages easy to find**: CGV, livraison, retours, confidentialité, mentions légales in the footer.
6. **Correct the contradictions** found by the site checks before adding new content.

## 4. Never

- Invent an author, a doctor, a pharmacist, credentials, a "laboratoire partenaire", awards, press logos,
  customer counts or "testé par nos experts" when no test exists.
- Present AI-generated text as personal experience ("j'ai testé") or list an AI as a human author.
- Use fake, bought, filtered or AI-written reviews (prohibited commercial practice in France/EU).
- Add health, dosage or effect claims to "look expert" — for Novalyx that breaks RUO, for Glykéa it turns
  a product into an unauthorised health claim.
- Change live pages or JSON-LD without the founder's OK; propose the change with file and location.

## 5. Verification

- Open each audited page on a phone (or Playwright screenshot, see webapp-testing) and check byline,
  dates, sources, legal links are visible.
- Check every source link and every Janoshik verify link opens and matches the batch shown.
- Validate JSON-LD (Article, Organization, Product) with validator.schema.org and Google's Rich Results
  Test (see schema-markup).

## Output format (phone-readable)

- **Constaté** — what the pages actually show (page, element, file:line if from code)
- **Manque / risque** — trust gaps and YMYL risks, most serious first
- **Proposé** — concrete fixes with exact wording in FR (and the EN/DE/NL keys to update)
- **À confirmer par le fondateur** — facts only he can confirm (who signs, documents he holds, partners
  who accept to be named)
