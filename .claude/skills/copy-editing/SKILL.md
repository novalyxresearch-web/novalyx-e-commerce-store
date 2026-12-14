---
name: copy-editing
description: "Use when editing, proofreading, tightening or checking existing copy for Novalyx, Aqualyx or Glykéa (product pages, emails, popups, ads, TikTok captions): French style, AI tells, unsupported claims, legal brand limits (RUO, no health claims), without rewriting from scratch."
---

# Copy editing (relecture et resserrage)

Adapted from coreyhaines31/marketingskills `skills/copy-editing` (MIT licence, © Corey Haines), rewritten standalone for Novalyx/Aqualyx/Glykéa. Seven-sweeps method kept; French examples and a brand-compliance sweep added.

Answer the user in French unless asked otherwise. Edit French copy in French, respecting French typography (espace insécable before « : ; ! ? », guillemets « », € after the number: "49 €").

## 1. Pick the edit mode first

| Mode | Input | What to do |
|---|---|---|
| A. Generic / slop | Bland supplier text, AI-sounding draft | Full sweeps; rebuild sentences from the facts. |
| B. Real voice | The user's own draft with an angle | Full sweeps, but keep their argument, vocabulary and emphasis. |
| C. Point edit | "Corrige cette phrase", "raccourcis ce titre" | **Skip the sweeps.** Change only what was asked plus the minimum around it. Return only the changed lines, each with a one-line reason. |

Principles: don't change the core message, every edit has a reason, preserve the author's voice, leave correct lines alone.

## 2. Sweep 0: brand and legal compliance (always first)

This one can block publication, so run it before style.

- **Novalyx (RUO)**: flag and remove any mention or implication of human/veterinary use, dosing, reconstitution for use, "cycles", protocols, effects on the body, health, fitness, muscle, fat loss, anti-aging, healing, sleep, libido, before/after, personal-use testimonials. Check the RUO statement is present: "Produit destiné exclusivement à la recherche en laboratoire. Ne convient pas à l'usage humain ou vétérinaire."
- **Aqualyx**: flag injection, medical, therapeutic and "stérile" claims (unless documented), "pour vos traitements".
- **Glykéa**: flag claims about blood sugar, glycémie, insulin effect, dosing, preventing complications, "contrôler votre diabète", medical advice. The product is a supply: describe the object.
- **All brands**: invented reviews, stats, customer counts, certifications ("qualité pharmaceutique", "grade médical", "certifié ISO") without a document; fake urgency ("plus que 2 en stock" not tied to real stock, timers that reset); discounts not based on the lowest price of the previous 30 days; missing condition on an offer ("livraison offerte" without "dès 49 €").

For each problem: quote the line, say why it's a risk (legal, platform ban, trust), give a compliant rewrite or `[À FOURNIR : preuve]`.

## 3. The seven sweeps

After each sweep, glance back at earlier ones so a fix doesn't break something already fixed.

### Sweep 1: Clarity
Can a first-time visitor understand it on a phone in one read?
- Sentences doing too much, unclear "il/ce/cela", jargon (HPLC, USP, ISO 3696) not explained for the audience that needs it, buried point.
- Fix: one idea per sentence, concrete nouns, point first.

### Sweep 2: Voice and tone
- Consistent vouvoiement / tutoiement, consistent "nous" vs brand name.
- No jump from friendly to administrative. Calm, precise, competent fits all three brands.
- Read aloud: if it sounds like a brochure, simplify.

### Sweep 3: "Et alors ?"
Every feature needs its practical consequence for the buyer.
- ❌ "Flacons en verre ambré." → ✅ "Flacons en verre ambré, qui protègent le contenu de la lumière pendant le stockage."
- Keep consequences factual and within brand limits (no health outcomes).

### Sweep 4: Prove it
- Every claim needs evidence nearby: document, number, review, policy.
- "Des milliers de clients satisfaits" → which number, from where? Otherwise cut or `[À FOURNIR : nombre de commandes]`.
- "Leader", "N°1", "le meilleur" → cut unless sourced.

### Sweep 5: Specificity
| Vague | Specific (only if true) |
|---|---|
| Livraison rapide | Expédiée sous 24 h ouvrées, livrée en 2–3 jours en France |
| Grand format | Boîte de 200 lingettes |
| Qualité contrôlée | Certificat d'analyse fourni pour chaque lot |
| Support réactif | Réponse sous 24 h par email, du lundi au vendredi |

Round numbers that feel invented are a red flag: check them.

### Sweep 6: Emotion (honest)
Does the copy connect with a real situation? Glykéa: the hassle of reordering from several shops, running out while travelling. Aqualyx: a lab waiting on a supplier. Novalyx: needing documentation for every lot. Use real situations, never fear about health or false loss aversion.

### Sweep 7: Zero risk (friction near the CTA)
- Delivery cost and delay visible before the cart?
- Returns policy and 14-day withdrawal right easy to find?
- Payment methods, contact, legal entity shown?
- Clear next step after clicking?

## 4. Quick-pass checks (when a full sweep isn't needed)

**Words to cut**: vraiment, très, extrêmement, tout simplement, en fait, afin de (→ pour), au niveau de, n'hésitez pas à.

**Words to replace with the fact**: innovant, premium, haut de gamme, révolutionnaire, unique, optimal, de qualité, solution. If you don't have the fact, flag it.

**Anglicisms** (in consumer French copy): "checker" → vérifier, "process" → processus/étapes, "booster" → augmenter, "best-seller" is acceptable.

**Sentences**: one idea, mostly under 20–25 words, important information first, vary length.

**Paragraphs**: 1–3 lines on mobile, one topic each, white space.

## 5. AI-tell check (run on every edit)

| Pattern | Example | Fix |
|---|---|---|
| Contrast reveal | "Ce n'est pas un simple flacon, c'est une garantie." | State the fact: "Chaque flacon est livré avec son certificat." |
| Negation list | "Pas d'attente, pas de frais cachés, pas de surprise." | Say what happens; keep one real absence. |
| Trailing pile-on | "...livré chez vous, rapidement, simplement, sans effort." | End at the claim. |
| Self-answered question | "Le résultat ? Une commande en 2 minutes." | "Vous commandez en 2 minutes." (if true) |
| Colon reveal | "Le plus : la livraison offerte." | Normal sentence with its condition. |
| Stock phrases | "Dans un monde où...", "Que vous soyez X ou Y", "Découvrez notre gamme", "Libérez le potentiel" | Cut; open with the reader's situation or the fact. |
| Em dashes in short copy | Headlines, buttons, subject lines, captions | Period, comma or colon. |

Cap: one fragment and one list of three per section. Fix from facts, not synonyms (synonym swaps create new tells).

Leave alone: genuine FAQ questions, a single "Sans engagement" near a CTA, a real list of three features, a comma clause that adds a new fact.

## 6. Common problems and fixes

- **Wall of specs**: add the practical "ce qui veut dire que..." to the 3–5 that matter.
- **Supplier copy pasted as-is**: rewrite in the brand voice; also bad for SEO (duplicate content).
- **Weak opening**: lead with what the reader needs, not the company story.
- **Buried CTA**: make it visible above the fold and repeat it.
- **Mixed audiences** (pros and individuals on one page): split the message or the page.
- **Machine-translated feel**: fix gender/number agreement, word order, false friends ("éventuellement" ≠ eventually, "actuellement" ≠ actually).

## 7. Expert panel (for high-stakes copy)

For a homepage, a key product page or a launch email, score the copy 1–10 through 3–4 personas, then revise the weakest points until each is ≥ 7:
- Product page: conversion copywriter, mobile UX writer, skeptical buyer from the target audience, compliance reviewer (brand rules in section 2).
- Email: email marketer, spam-filter reviewer, target customer, compliance reviewer.
Scores are a thinking tool, not data: don't present them as measurements.

## 8. Refreshing old copy

When a page is ageing (traffic dropping, product changed, prices or delivery times outdated): update facts first (prices, delays, formats, documents), then check search intent of the page's main query, then rerun sweeps 1, 4 and 5. Refresh if the angle still fits; rewrite if the product or audience changed.

## 9. Output format

- Point edit: changed lines only, "avant → après" + reason.
- Full edit: (1) compliance issues first, blocking ones marked **BLOQUANT**; (2) edited copy; (3) short list of the main changes with reasons; (4) `[À FOURNIR]` items the user must supply.
- If the user asks for "just the corrected text", give only that.

## 10. Questions if missing

1. Which brand and where will it appear (site, email, ad, TikTok)?
2. What should the reader do after reading?
3. What proof do you have for the claims?
4. Is it new copy or a refresh?

## Guardrails

- Brand rules in section 2 override style preferences: a compliant flat sentence beats a punchy risky one.
- Never add reviews, numbers, certifications or urgency during an edit. Never remove an offer's condition to shorten a line.
- Many ad platforms forbid research peptides (Novalyx); if the copy is for ads, say so honestly.
- Edit only; don't publish or send anything.

Related skills: copywriting (new copy), cro, marketing-psychology, ab-testing, no-ai-look, emails, popups.
