---
name: product-marketing
description: Use when creating, updating or checking the brand context doc for Novalyx, Aqualyx or Glykéa (audience, positioning, proof, objections, voice, words to avoid), or before any marketing task when that context is missing or the audience or positioning changed.
---

# Brand context doc (one per brand)

Adapted from coreyhaines31/marketingskills `skills/product-marketing` (MIT licence, © Corey Haines), including its brand-voice reference, rewritten standalone for Novalyx Research, Aqualyx Lab Solutions and Glykéa (e-commerce, France/EU). SaaS parts (B2B buying committees, codebase auto-draft from package.json, ad-account agent rules) removed or simplified. Answer the user in French unless asked otherwise.

## Why this exists

Every marketing task (copy, emails, TikTok, ads, launch, comparison pages) needs the same foundation: who buys, why, what proof exists, how the brand talks, and what it must never say. Writing it once per brand stops the founder from repeating himself and stops drafts from drifting into forbidden claims.

**Rule for Claude**: before any marketing work for a brand, look for its context doc (in the conversation, in project knowledge, or in the repo, e.g. `.claude/brand-context/<brand>.md` if it has been created). If it exists, use it and ask only what's missing for the task. If it doesn't, ask the 5–8 most important questions from the template below for the task at hand, then offer to build the full doc. Keep it up to date when the user corrects something.

## Workflow

### Step 1 — Find existing context
- Search for an existing doc for the brand. If found: summarise it in a few lines (version, last changes) and ask which sections need updating.
- If none: offer two ways:
  1. **Draft from what exists** (recommended): read the brand's site pages in the repo (homepage, product pages, about, FAQ, meta descriptions), past posts or emails the user shares, then draft every section and ask "Qu'est-ce qui est faux ? Qu'est-ce qui manque ?"
  2. **Interview**: one section at a time, short questions, confirm, move on. Never dump all questions at once (the user is on a phone).

### Step 2 — Fill the sections
Push for **the customers' own words** (reviews, DMs, TikTok comments, support emails). Exact phrases beat polished descriptions. Never invent a metric, a customer, a testimonial, a value's cost or a proof point: leave it blank and ask.

### Step 3 — Save (with permission) and version
- Show the full doc, ask for corrections.
- With the user's OK, save it in the repo as `.claude/brand-context/<brand>.md` (one file per brand: `novalyx.md`, `aqualyx.md`, `glykea.md`), or keep it in the conversation/project if the user prefers.
- New doc: version v1 + changelog line. Each real change: bump the version, update the date, add one changelog line at the top saying what changed and why (e.g. "v3 (2026-12-14) — Added pharmacies as a second audience after 4 pro orders"). Typo fixes: no bump.

## Sections to capture

1. **Product overview** — one-liner; what it is in 2–3 sentences; the shelf it sits on (how buyers search for it); price range and pack logic; sales channels.
2. **Audience** — who buys (consumer, caregiver, lab, researcher, pharmacy, distributor), what job they hire the product for, buying situation (urgent restock, planned purchase, institutional order). For pro buyers: user vs person who approves the purchase.
3. **Problems before finding us** — what's annoying with current options (price, stock-outs, slow delivery, unclear quality, no documents), what it costs them, the emotional side (worry, hassle).
4. **Competitive landscape** — direct competitors (same product), secondary (different way to get the same thing: pharmacy counter, Amazon, distributor), indirect (doing without). How each falls short, factually. See **competitors** for public comparison rules.
5. **Differentiation** — what we do that alternatives don't (documents, batch traceability, pack sizes, delivery speed, service, price per unit). Only provable points.
6. **Objections & anti-personas** — top 3 objections and honest answers; who is NOT a customer (and for Novalyx: anyone seeking human use; we refuse that customer).
7. **Switching forces** — Push (frustration with current option), Pull (what attracts them to us), Habit (what keeps them where they are), Anxiety (what worries them about switching: quality, delivery, legitimacy).
8. **Customer language** — verbatim phrases for the problem and for us; words to use; words to avoid (with reason); glossary.
9. **Brand values** — 3–5 short sayable phrases. For each: one line of meaning, and **what it costs us** (a value that costs nothing is a slogan). Example: "On publie chaque COA — ça nous coûte une analyse par lot et nous empêche de vendre un lot non testé."
10. **Brand voice** — see the voice method below.
11. **Proof** — real numbers (orders shipped, delivery times, analysis results), real customers who agreed to be named, real reviews with source, documents (COA, conformity certificates, CE marking where applicable). Each with source and date.
12. **Compliance limits** — what this brand may never say (pre-filled below; keep it and extend it).
13. **Goals** — main business goal this quarter, the key conversion action, current numbers if known.
14. **Paid ads (only if used)** — target cost per order or ROAS that keeps it profitable, monthly budget, which platforms allow the products, and what Claude may do (draft, analyse, recommend) vs never without approval (spend, publish, change budgets).
15. **Learnings** — what was tested and learned (see below). Starts empty.

## Template (copy for each brand)

```markdown
# [Brand] — contexte marketing
**Version :** v1 · **Mis à jour :** [YYYY-MM-DD]

## Produit
**En une phrase :**
**Ce que c'est :**
**Rayon / comment on nous cherche :**
**Prix et formats :**
**Canaux de vente :**

## Audience
**Acheteurs :**
**Job à accomplir :**
**Situation d'achat :**
**Qui utilise / qui valide l'achat (pro) :**

## Problèmes avant nous
- 

## Concurrence
**Directe :** [nom] — limite factuelle (source, date)
**Secondaire :**
**Indirecte :**

## Différenciation (prouvable)
- 

## Objections
| Objection | Réponse honnête |
|---|---|

**Anti-personas :**

## Forces de changement
**Push :** **Pull :** **Habitude :** **Anxiété :**

## Langage client (verbatim)
- « … » — [source]
**Mots à utiliser :**
**Mots interdits (et pourquoi) :**

## Valeurs
1. [phrase] — sens : … — *ce que ça nous coûte :* …

## Voix
| Attribut | Veut dire | Ne veut pas dire | Exemple réel |
|---|---|---|---|
**Ton par contexte :** support / lancement / erreurs / B2B / réseaux / légal

## Preuves
| Preuve | Source | Date |
|---|---|---|

## Limites de conformité
- 

## Objectifs
**Objectif principal :** **Action de conversion :** **Chiffres actuels :**

## Publicité payante (si utilisée)
**Coût par commande cible / ROAS plancher :** **Budget :** **Plateformes autorisées :**
**Claude peut :** rédiger, analyser, recommander · **jamais sans accord :** dépenser, publier, modifier budgets

## Apprentissages
| Date | Apprentissage | Preuve | S'applique à | Statut |
|---|---|---|---|---|

## Historique
- v1 ([date]) — Création.
```

## Pre-filled compliance limits (always include, never remove)

- **Novalyx Research** (research peptides): Research Use Only. Never human use, dosing, protocols, cycles, health, fitness, anti-aging or before/after content. Proof = analytical documents (COA, HPLC, mass spec), not effects. Many ad platforms and some payment providers forbid these products: plan around it honestly.
- **Aqualyx Lab Solutions** (bacteriostatic and lab waters): sold to labs and professionals; no medical or injection claims.
- **Glykéa** (diabetes daily-care supplies: syringes, alcohol wipes, CGM sensor patches, insulin cooling pouches): supplies, not treatment. No claims about blood sugar, dosing or health outcomes; no medical advice. Purchase data can reveal health information (GDPR special category).
- All brands: France/EU law (consumer code, GDPR/CNIL consent for email, SMS and cookies). No fake scarcity, fake reviews or invented stats.

## Brand voice method

Voice is how the brand always sounds; tone is how much of it you turn up or down for a moment. Build it from evidence, not three adjectives picked at random ("friendly, bold, expert" describes everyone).

**Sources, strongest first**: copy that performed (best email, best TikTok, best-converting page, by numbers); the founder's own writing (DMs, posts, emails — a solo brand usually sounds like its founder); how he explains the product out loud; customer reviews (vocabulary more than voice); copy he'd never write (a competitor page that feels wrong — saying why defines the edges fast).

**Steps**
1. Collect 10–20 samples, each with channel and result if known.
2. Note observable traits: sentence length, "je"/"nous"/"on", tutoiement or vouvoiement, jargon level, numbers vs stories, humour and where, how bad news is handled.
3. Write 3–5 attributes, each with **means / doesn't mean / real line**. The "doesn't mean" column does the work.
4. Test: put an unlabeled draft next to a competitor's copy; someone who knows the brand should spot which is ours.
5. Confirm with the user. Voice is his choice.

**Illustrative attributes** (to confirm, not to impose):

| Brand | Attribute | Means | Doesn't mean |
|---|---|---|---|
| Novalyx | Exact, lab-like | Specs, purity figures, batch numbers, sober tone | Cold or full of hype like "pharma grade ultra pure" |
| Aqualyx | Reliable supplier | Clear specs, stock, lead times, documents | Selling medical use |
| Glykéa | Practical and warm | Daily-life tips on storage, organisation, delivery | Medical advice or pity |

**Tone by context** (fill one row per channel the brand uses)

| Context | Turn up | Turn down | Rule of thumb |
|---|---|---|---|
| Support | Calm, steps, ownership | Humour, marketing | Answer first; if it's our fault, say it in line one |
| Launch | Specifics: what's new, for whom, one real number | Superlatives | If it would read the same with a competitor's name, it's too generic |
| Errors/site messages | What happened, what to do | Blame, jokes | One sentence each |
| B2B emails | Peer-to-peer, short, one ask | Hype, feature lists | Write like one pro to another |
| TikTok/social | Personality, founder's voice | Corporate hedging | Loosest the brand gets, still inside the limits |
| Legal, billing, recalls | Precision | Personality | Exact facts, dates, next steps |

**Before/after (Glykéa, illustrative)**
- Before: « Découvrez notre solution innovante pour simplifier votre quotidien ! »
- After: « 100 lingettes, livrées en 48 h, dans une boîte qui tient dans le sac. »

**Brand word lists**: terms we own (always the same name for the same thing), customer words, never-use words **with the reason** (a list without reasons gets ignored), category clichés to avoid.

**Founder's personal voice**: if he posts as himself, keep a short separate profile (openings, closings, sentence habits, emoji use, things he never says) and refresh it from his edits to drafts — those edits are the best voice data available.

## Maintaining Learnings

The changelog says how the doc changed; **Learnings** says what the shop learned by shipping.
- One row per learning, specific enough to change a draft ("Les hooks prix-par-unité battent les hooks émotionnels sur TikTok Glykéa", not "être plus clair").
- Evidence: the test or campaign, with numbers and sample size.
- Status: `active`, `watch` (one data point, retest), `retired` (with why; keep it so nobody retests a settled question).
- Only add: tests that reached their planned sample, patterns seen in 2+ campaigns, decisions the user made with a reason, corrections he gave more than once. Any skill finishing a test can propose a row; add it after the user approves.

## Tips

- Ask specific questions ("Quelle est la première chose que les clients te demandent avant d'acheter ?") rather than abstract ones.
- Ask for examples; confirm each section before moving on.
- Skip sections that don't apply (e.g. paid ads for Novalyx if no platform allows them).

## Related skills

Every drafting skill should read this doc first: **copywriting**, **copy-editing**, **emails**, **social**, **ad-creative**, **paid-ads**, **launch**, **competitors**, **referrals**, **repeat-purchase**, **cold-email**, **customer-research** (to fill Customer Language and Switching forces).
