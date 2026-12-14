---
name: programmatic-seo
description: "Use when planning SEO pages at scale from a template and data for Novalyx, Aqualyx or Glykéa: product-attribute, compatibility, glossary, comparison, use-case or multilingual page sets, and checking a page set is not thin, doorway or scaled-content abuse."
---

# Programmatic SEO for e-commerce

Adapted from coreyhaines31/marketingskills `skills/programmatic-seo` (MIT licence, © Corey Haines), rewritten standalone for Novalyx/Aqualyx/Glykéa. E-commerce playbooks inlined; SaaS playbooks removed; RUO and medical guardrails added.

Answer the user in French unless he asks otherwise. The sites are React apps on Vercel: when the plan needs code, describe the data file, the route and the template so a coding session can build it.

## What it is, and the trap

Programmatic SEO = one template + one dataset = many pages, each targeting one search pattern (e.g. "seringue [volume] [aiguille]"). Done well, it captures long-tail searches no one else serves. Done badly, it produces hundreds of near-identical pages that Google treats as spam.

Google's spam policies name the risks directly:
- **Scaled content abuse**: many pages generated mainly to rank, with little value for users, however they are produced (by hand, template or AI).
- **Doorway abuse**: many similar pages that funnel users to the same place (classic example: one page per city with the same text).
- **Thin affiliate / duplicate content**: pages that only restate what exists elsewhere.

Rule of thumb: **50 great pages beat 2,000 thin ones.** If a page would not be worth showing a customer who landed on it, do not generate it.

## Before starting (ask only what is missing)

1. Which brand, which site language(s) (FR first, EN/DE?), and what a page should lead to (product page, category, B2B quote request).
2. The search pattern and its variables (what repeats, what changes).
3. The data: where it comes from, who checks it, how often it changes.
4. How many pages are realistic, and how many have real search demand.
5. Site authority today (Search Console clicks, referring domains). A young site should start with 20–50 pages, not 500.

## Core principles

1. **Unique value per page.** Each page must answer something the others don't: different specs, different compatibility, different use, different data. Swapping one word is not enough.
2. **Data you own wins.** Strongest to weakest: your own data (specs you measured, COAs, stock, sales patterns aggregated), product data from manufacturers, customer questions you received, licensed data, public data anyone can copy.
3. **Intent match.** Look at the current top results for 3 sample queries. If Google shows guides, a product grid won't rank, and vice versa.
4. **Subfolders, not subdomains.** `aqualyxlab.com/guides/eau-bacteriostatique-vs-eau-sterile/`, not `guides.aqualyxlab.com`.
5. **Index only pages that deserve it.** Thin variations get `noindex` or are not built.

## Playbooks that fit these shops

| Playbook | Pattern (FR) | Brand fit | Unique value must come from |
|---|---|---|---|
| **Product attribute pages** | "seringue 0,5 ml aiguille 8 mm", "eau bactériostatique 30 ml" | Glykéa, Aqualyx | Real specs, compatible items, packaging, stock, photos per variant |
| **Compatibility pages** | "patch [capteur] compatible", "pochette isotherme pour stylo [type]" | Glykéa | Exact dimensions, fit notes, photos, what is NOT compatible |
| **Glossary** | "qu'est-ce que [terme]" | All | Clear definition, why it matters when buying, related products |
| **Comparisons** | "[A] vs [B]", "eau stérile ou eau bactériostatique" | Aqualyx, Glykéa | Honest table, when each one fits, sources |
| **Use-case / audience pages** | "[produit] pour laboratoire universitaire", "kit voyage diabète" | Aqualyx (B2B), Glykéa (logistics only) | Specific needs, quantities, documents (COA, FDS/SDS), bundles |
| **Compound reference pages** | "[nom] CAS [numéro]", "[nom] fiche technique" | Novalyx | CAS number, formula, molecular weight, purity method, COA, storage, RUO notice |
| **Curation** | "meilleures glacières pour insuline en voyage" | Glykéa | Honest criteria; include competitors when they are better for a case |
| **Translations** | Same page in EN/DE/ES | All | Real translation and local units/regulations, with `hreflang` |

Playbooks to **avoid** here:
- **City/location pages** ("seringues Lyon", "eau bactériostatique Marseille"): online shops ship everywhere, so these are pure doorways. Only acceptable if there is genuinely local content (a real pickup point, a local stockist list).
- **"[Peptide] for [goal/condition]"**, "[peptide] dosage", "[peptide] protocol", "[peptide] results/avant-après": forbidden for Novalyx (RUO).
- **"[Product] pour [maladie/symptôme]"** or anything implying a health outcome: forbidden for Glykéa and Aqualyx.
- Mass AI-written pages with no data behind them.

You can layer playbooks (e.g. "kit voyage diabète pour [durée de séjour]") only if each combination really changes the content (quantities, checklist), not just the title.

## Implementation steps

### 1. Pattern and demand
- List the pattern and variables, count the combinations.
- Check demand: Google autocomplete, "Autres questions posées", Search Console queries already showing impressions, competitors' page lists. Drop combinations nobody searches.
- Start with the top 10–20% of combinations by demand.

### 2. Data model
One row per page, stored as a JSON/CSV file in the repo (or the product catalogue). Typical fields:
- `slug`, `title`, `h1`, `meta_description` (unique, ≤ 155 characters)
- the variables (volume, gauge, grade, CAS, etc.)
- **unique content fields**: specs, notes, comparisons, FAQ answers written or checked by the user
- `related` slugs, `product_ids` to link to, `sources` (URLs of manufacturer leaflets, standards)
- `index: true/false`, `last_checked` date

### 3. Template
- H1 with the target query in natural words
- A short intro written from the data (not "Découvrez notre [X] de qualité")
- Data block: specs table, compatibility list, COA/FDS download, storage conditions
- Conditional sections: only render a section if the row has data for it (no empty headings, no filler)
- FAQ from real customer questions (with `FAQPage` only if the answers are visible on the page)
- Links: to the product/category, to 3–5 sibling pages, back to the hub
- Brand-specific footer notice (see Guardrails)
- Structured data: `Product`/`Offer` on product-like pages, `BreadcrumbList` everywhere, `DefinedTerm` on glossary pages (see **schema-markup**)

### 4. Internal linking (hub and spoke)
- One hub page per set (e.g. `/guides/seringues/`) listing all spokes, linked from the main menu or category.
- Spokes link to siblings and to the hub; breadcrumbs on every page.
- No orphan pages; one XML sitemap per page type.
- See **site-architecture** for URL and menu structure.

### 5. Rendering and indexing on React/Vercel
- Pages must be in the HTML Google receives: pre-render or server-render them (static generation at build time is ideal for a few hundred pages). A client-only React route that fills content after load is a risk.
- Unique `<title>`, meta description, canonical (self-referencing) and `hreflang` per language, rendered server-side.
- Thin or duplicate variants: `noindex` or not generated at all. Never canonicalise many different pages to one to "hide" them.
- Roll out in waves (20–50 pages), watch indexing in Search Console for 2–4 weeks, then extend.

## Quality checks before launch

Content
- [ ] Each page answers its query better than a generic category page would
- [ ] At least one data block unique to the page (specs, compatibility, COA, comparison)
- [ ] No sentence that is identical on more than a few pages except the legal notice
- [ ] Facts checked against manufacturer/supplier documents; sources listed
- [ ] Brand guardrails respected (read 5 random pages fully)

Technical
- [ ] Unique title and meta description; one H1
- [ ] Server-rendered HTML contains the content
- [ ] Canonical, hreflang, breadcrumbs, structured data valid
- [ ] In the sitemap, linked from the hub, no conflicting `noindex`
- [ ] Fast on mobile (most of these shoppers are on phones)

## After launch

Track per page set: indexed / submitted (Search Console "Pages"), impressions and clicks, orders or quote requests from those pages.

Warning signs: many pages "Crawled – currently not indexed" or "Duplicate without user-selected canonical" (Google finds them thin or duplicate), impressions with zero clicks (titles don't match intent), a manual action. Response: merge or improve weak pages, noindex the rest, don't add more pages until the first wave is indexed.

Common mistakes: swapping one word in identical text; two pages targeting the same query (cannibalisation); pages with no demand; stale data (prices, stock, discontinued items); pages built for Google that shoppers would bounce from.

## Output format

**Strategy**: opportunity (pattern, combinations, demand, competition), which playbook and why, first wave size, risks.
**Template spec**: URL pattern, title/meta pattern, data fields, section outline with conditions, internal links, schema, guardrail notice.
**Data sheet**: 5–10 example rows filled in, so the user can check them.

## Guardrails

- **Novalyx (RUO)**: pages are chemical/analytical reference pages only: identity, CAS, formula, purity and method, COA, storage, handling for laboratory use. Never benefits, mechanisms "in the body", dosing, reconstitution-for-use protocols, human or animal use, fitness/anti-aging/weight wording, testimonials or before/after. Every page shows: "For research use only. Not for human or veterinary use." Do not build pages targeting queries with human-use intent (dosage, cycle, results, side effects), even if they have volume.
- **Aqualyx**: laboratory and professional use. No pages or copy about injecting, reconstituting medicines for patients, cosmetic or medical use. Grades and specs must match supplier documents.
- **Glykéa**: supplies, compatibility, storage and travel logistics only. No claims about blood sugar, insulin dosing, health outcomes or treatment; no medical advice. Add "Ces informations ne remplacent pas l'avis de votre médecin ou pharmacien." on health-adjacent pages, and cite official sources (manufacturer leaflet, ANSM, HAS). Name third-party device brands only to state factual compatibility, without implying endorsement.
- No invented statistics, fake reviews or fake "X clients satisfaits" counters on generated pages.
- Do not scrape competitors' text or product photos.

Related skills: seo-audit, site-architecture, schema-markup, ai-seo, content-strategy, competitors, link-building, copywriting.
