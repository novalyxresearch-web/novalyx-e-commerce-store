---
name: ai-seo
description: "Use when trying to get Novalyx, Aqualyx or Glykéa cited or recommended in AI answers (ChatGPT, Perplexity, Google AI Overviews/AI Mode, Gemini, Claude), checking why AI cites a competitor, AI crawler access, llms.txt, or writing pages AI can quote, in French and English."
---

# AI SEO (être cité par ChatGPT, Perplexity, Google IA)

Adapted from coreyhaines31/marketingskills `skills/ai-seo` (MIT, © Corey Haines), rewritten standalone for Novalyx/Aqualyx/Glykéa: e-commerce focus, French examples, RUO/medical guardrails; reference files, scripts and tool/partner plugs removed and the essentials inlined.

Answer the user in French unless he asks otherwise.

Traditional SEO gets a page ranked; AI SEO gets it **cited** (quoted as a source) and, harder, **recommended** (put on the shortlist). Good classic SEO is still the base: pages that rank well tend to be the ones AI engines retrieve. For technical/on-page SEO use seo-audit; for JSON-LD use schema-markup; for URLs, categories and hreflang use site-architecture.

## Guardrails first (read before any content plan)

- **Novalyx Research** (Research Use Only peptides): never create or optimise content for human-use queries: dosing ("BPC-157 dosage"), protocols, cycles, injection, benefits for health, fitness, weight loss, anti-aging, before/after. Don't try to be cited in those answers, even indirectly (no "what users report" pages). Legit targets are research-side: what a certificate of analysis (COA) contains, HPLC/MS purity, lyophilised storage, lab handling, traceability, RUO status, shipping to institutions. Every page carries the RUO statement in text.
- **Aqualyx Lab Solutions** (bacteriostatic and lab waters for labs/professionals): no medical or injection claims; describe composition, grade, packaging, storage, lab uses, documentation.
- **Glykéa** (diabetes daily-care supplies): supplies, not treatment. No claims about blood sugar, dosing or health outcomes, no medical advice. Practical, product-level content is fine (choosing a cooling pouch for travel, how a CGM sensor patch is sized, how to store wipes), always pointing to the healthcare team and official sources (ANSM, HAS, Fédération Française des Diabétiques, manufacturer leaflets) for anything medical.
- No invented statistics, studies, awards, expert quotes or reviews. A quote needs a real, named person who agreed to it. Product facts (temperature hold time, purity, size) only if measured or documented, with the source.
- No astroturfing: no fake forum posts, no paid "independent" reviews without disclosure, no sock-puppet Reddit or Doctissimo answers, no Wikipedia page written by the brand.
- Honest limits: Google Merchant Center / Shopping and most ad platforms restrict or refuse peptides and some medical products. Don't promise AI shopping visibility for Novalyx; check policy before planning feeds for Glykéa.

## Before starting

Ask (or infer from the site) if not given:
1. **Which brand and market**: France only, EU, English-speaking buyers?
2. **Queries that matter**: the 10–20 questions a real buyer types into ChatGPT/Perplexity before buying.
3. **Current state**: do the brand's pages show up in AI answers today? Who is cited instead?
4. **Content inventory**: product pages, category pages, guides, FAQ, COA library, blog.
5. **Rendering**: is the text present in the raw HTML (prerendered/SSR) or only after JavaScript? A React single-page app that renders client-side may look empty to some AI crawlers.

## How AI search works (short version)

- Each engine retrieves from a search index: Google's for AI Overviews/AI Mode and Gemini, a Bing-based index for ChatGPT search and Copilot, other indexes (e.g. Brave) for some assistants. If a page is not indexed by the engine behind an assistant, it cannot be cited there. Check indexing (Search Console, Bing Webmaster Tools) before writing anything.
- Engines **fan out** one question into several related sub-queries. Cover the topic cluster around a product, not just one keyword.
- Google says AI Overviews/AI Mode need no special markup, no separate "AI content" and no special files. Other assistants do reward clear, extractable structure. So: one page for humans, well structured, works for all.
- Answers are non-deterministic. One test run is an anecdote; measure rates over several runs.

## AI visibility audit

### Step 1 — Test real buyer questions

Write 10–20 prompts the way people actually ask, in the buyer's language, spread across stages. Examples:

| Stage | Glykéa | Aqualyx | Novalyx |
|---|---|---|---|
| Problem | « comment transporter son insuline en été en voyage » | "bacteriostatic water vs sterile water for lab reconstitution" | « comment lire un certificat d'analyse peptide » |
| Solution | « meilleure pochette isotherme insuline » | « eau bactériostatique laboratoire fournisseur France » | « fournisseur peptides recherche avec COA HPLC Europe » |
| Brand | « Glykéa avis » / « Glykéa ou [concurrent] » | "Aqualyx Lab bacteriostatic water" | « Novalyx Research fiable ? » |
| Purchase | « patch capteur CGM livraison rapide France » | "bacteriostatic water 30 ml bulk lab" | « Novalyx délai livraison laboratoire » |

Drop prompts that would not change sales (pure glossary questions) and anything in the guardrail red zone.

Run each prompt 3–5 times on ChatGPT, Perplexity, Google (AI Overview/AI Mode), optionally Gemini/Claude. Log:

| Prompt | Engine | Runs | Brand cited | Brand recommended | Who is cited instead | Which URL |
|---|---|---|---|---|---|---|
| … | ChatGPT | 5 | 1/5 | 0/5 | competitor X, forum Y | /blog/… |

### Step 2 — Read the citation pattern

When a competitor is cited and you aren't, compare: structure (can a sentence be lifted as-is?), facts with sources, freshness (dated updates), structured data, and third-party presence (forums, directories, press, marketplaces). Turn findings into work:
- AI says something wrong or vague about you → the page that should state that fact doesn't state it plainly. Fix that page first.
- You're absent → the sources the engine cites are your target list for PR, directories and partnerships (see link-building, public-relations).

### Step 3 — Extractability check per priority page

| Check | Pass/Fail |
|---|---|
| First paragraph says plainly what the product is, for whom, key spec | |
| Self-contained answer blocks (make sense without the rest of the page) | |
| Facts with sources and dates (COA date, test method, norms) | |
| Comparison table where buyers compare | |
| FAQ in natural-language questions, visible on the page | |
| Price, stock, shipping and returns in HTML text | |
| Author or responsible person named on guides, with relevant background | |
| Updated date reflects a real content change | |
| Headings phrased like the questions people ask | |
| Text present in raw HTML (view source), not only after JS | |
| Crawler policy matches goals (below) | |

### Step 4 — AI crawler access (robots.txt, CDN)

Bots have different purposes; decide for each, don't lump them:
- **Search/discovery** (needed to be cited): `OAI-SearchBot` (ChatGPT search), `PerplexityBot`, `Claude-SearchBot`, plus `Googlebot` and `Bingbot`.
- **User-triggered fetch** (an assistant opening a page for a user): `ChatGPT-User`, `Claude-User`, `Perplexity-User`.
- **Model training** (optional opt-out, does not by itself block citations): `GPTBot`, `ClaudeBot`, `Google-Extended` (Gemini training/grounding controls; it doesn't affect normal Google Search ranking).

Default: one `User-agent: *` group that allows crawling, then named groups only for deliberate exceptions (e.g. a training opt-out). A named group replaces the `*` rules for that bot, so an over-specific allowlist can silently block search bots. Also check Vercel/CDN firewall or bot-protection settings, which can block bots even when robots.txt allows them. A robots.txt that returns 4xx is treated as allow-all; 5xx as disallow-all.

## Optimisation: three pillars

### 1. Structure — make it extractable

AI lifts passages, not pages. Patterns that work:
- **Definition block** for « qu'est-ce que… »: one or two sentences, then detail.
  > « L'eau bactériostatique est une eau stérile contenant 0,9 % d'alcool benzylique, un conservateur qui limite la prolifération bactérienne après ouverture du flacon. Aqualyx la conditionne en flacons de 10 et 30 ml pour un usage en laboratoire. » (only if those specs are true)
- **Steps** (numbered) for « comment… » questions.
- **Comparison table** for « X ou Y » questions (fair, with criteria; biased tables get ignored).
- **Spec table** on product pages: format, volume, composition, storage, shelf life, documentation available.
- **FAQ** with real customer questions (from emails, DMs, TikTok comments).

Rules: lead each section with the direct answer; keep key answer passages short (about 40–60 words is a common heuristic, not a measured optimum); H2/H3 phrased like real questions; tables for comparisons, numbered lists for processes; one idea per paragraph. Don't chop pages into tiny fragments "for AI" (Google warns against it); normal headings and paragraphs are right.

### 2. Authority — make it citable

The Princeton GEO study (Aggarwal et al., KDD 2024, GEO-bench) measured content changes against a baseline:

| Method | Visibility change in the study | How to apply here |
|---|---|---|
| Add quotations | +41% | Real, named expert or partner lab quote, with permission |
| Add statistics | +31% | Your own measured data (e.g. pouch temperature test), dated, with method |
| Fluency | +28% | Clear, well-edited French; no keyword soup |
| Cite sources | +27% | ANSM, HAS, pharmacopée, manufacturer leaflets, peer-reviewed papers |
| Technical terms | +18% | HPLC, lyophilisat, alcool benzylique, used correctly |
| Easy to understand | +14% | Explain each term once |
| Authoritative tone | +10% | Precise, calm, no hype |
| Keyword stuffing | −8% | Hurts. Avoid. |

Effects depend on rank (in the study, citing sources helped lower-ranked pages much more than top-ranked ones). Never translate these percentages into a forecast for the user.

Authority in practice for these shops:
- **Original data beats everything**: COA library with batch, date, lab, method (Novalyx/Aqualyx); a documented temperature-hold test for cooling pouches, with conditions (Glykéa).
- **Named responsibility**: who writes or checks the guides, with real background; no invented "Dr." personas.
- **Freshness**: update facts when they change, then update the visible « Mis à jour le » and `dateModified`. A date swap without real change is misleading; keep the original publication date.

### 3. Presence — be where AI looks

Own pages are often the main cited source for product facts, while recommendations ("best X") lean on third-party consensus. Surfaces that matter in France/EU:
- Genuine customer reviews on a review platform, collected for every buyer, displayed honestly (French law requires saying whether and how reviews are verified).
- Specialist press, lab and pharmacy trade sites, distributor or institution supplier listings (Aqualyx, Novalyx).
- Patient-association resources and diabetes media where a product can be listed or reviewed on its merits (Glykéa), never through hidden paid placements.
- YouTube/TikTok videos with accurate titles, captions and descriptions: assistants read the text layer, not the video.
- Reddit and forums: only as a real, identified participant answering questions; never the whole strategy.
- Consistency: the same one-line description of the brand on the site, social bios, marketplaces and directories. Models look for consensus.

## E-commerce specifics

- **Product pages**: first paragraph = what it is, for whom, the key spec; spec table; price in euros incl. VAT, stock status, delivery time and cost, returns policy, all as text. Product JSON-LD matching the visible page (schema-markup).
- **Category pages**: a short intro that answers « quel … choisir » with criteria, not filler text.
- **Guides**: one guide per real buyer question, linked to the relevant products and back from them.
- **Multilingual**: language changes which sources get cited. Build the English prompt list from English-speaking buyers' wording, don't translate the French list literally. Report each language and engine separately. Prices, currency, shipping zones and legal info must be right in each language version.
- **AI shopping surfaces** (ChatGPT shopping results, Google AI Mode product results): worth effort only for shippable consumer products that the platforms accept. Glykéa may fit if policies allow it; Novalyx very likely won't. If pursued: accurate title, brand, GTIN when it exists, price, availability, shipping and returns, real images, identical across feed, page and structured data. Never fabricate reviews, availability or discounts.

## Machine-readable extras (optional)

Google doesn't need them. They can help other assistants and agents:
- **`/llms.txt`**: a short Markdown overview: who the brand is, what it sells, for whom (with the RUO line for Novalyx), links to key categories, shipping/returns, COA library, contact.
- A plain, crawlable **price/catalogue page** in HTML (not only JS, not only PDF). PDFs can be kept as downloads but shouldn't be the only place a fact lives.
- Semantic HTML (`<main>`, `<nav>`, headings, labelled buttons, `alt` text) helps agents read and use the site; see web-design-guidelines.

## Monitoring

Monthly, by hand, no paid tool needed:
1. Same 20 prompts, 3–5 runs each, per engine and language.
2. Log rate with sample size ("cité 3/5"), cited URL, competitors cited, accuracy of what's said about the brand.
3. Compare month over month; act on wrong facts first.
4. Google Search Console: AI Overviews/AI Mode traffic is included in Search performance reports (check the current report options); it doesn't measure ChatGPT or other assistants. In analytics, watch referrals from chatgpt.com, perplexity.ai, gemini.google.com, and branded searches/direct visits, which often follow an AI mention.

Paid trackers exist (e.g. Otterly, Peec AI, Semrush and Ahrefs AI features) if volume justifies it later.

## What not to do

1. Separate "AI versions" of pages or mass-generated thin pages (spam risk).
2. Pages cut into tiny fragments.
3. Fake mentions, invented awards, self-owned "independent" review sites, bulk forum posts.
4. Blocking search bots while meaning to block training bots.
5. Main content only rendered by JavaScript.
6. Cosmetic "updated" dates.
7. Keyword stuffing.
8. Anything in the guardrail red zone, even if competitors do it and get cited.

## Output format

When asked for an AI SEO plan or audit, deliver in French:
1. Prompt list with stage, language and current citation rate.
2. Gaps found (structure, facts, crawl access, third-party presence), each with the page concerned.
3. Prioritised actions (impact × effort), page by page, with example answer blocks written in the brand's voice and within guardrails.
4. What to re-measure next month.
