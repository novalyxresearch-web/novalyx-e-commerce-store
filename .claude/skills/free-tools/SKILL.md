---
name: free-tools
description: "Use when planning a free interactive tool on a brand site (calculator, checklist generator, quiz, finder) to bring SEO traffic, links and customers to Glykéa, Aqualyx or Novalyx: idea, scoring, MVP scope, lead capture, SEO, measurement."
---

# Outils gratuits (calculateurs, quiz, générateurs) comme levier marketing

Adapted from coreyhaines31/marketingskills `skills/free-tools` (MIT licence, © Corey Haines). Rewritten to work standalone for three e-commerce brands; reference files inlined, SaaS examples replaced. Answer in French unless asked otherwise.

## Principles

- Solve one real, repeated problem of the buyer, right next to what the shop sells.
- Simple beats clever: one input screen, one clear result, works on a phone.
- Worth building only if expected customers/leads × value > build + maintenance time.
- The result should lead naturally to a product ("Il vous faut ~6 boîtes de 100 lingettes par mois → Voir le pack 6").

## Tool types

- **Calculator**: a number for a decision (quantities, costs, shipping, how long a stock lasts).
- **Generator**: a ready-to-use output (checklist, label, packing list).
- **Finder/quiz**: picks the right product or format for the visitor.
- **Checker**: verifies something (compatibility, size).
- **Library/reference**: a searchable table (specs, conversions, glossary).

## Ideas by brand (pre-filtered for compliance)

**Glykéa**
- "Calculateur de réassort" : the visitor enters how many injections, wipes or sensor changes they already do per day/week (their own numbers) → monthly quantity and the matching pack. Never suggests how many injections or what dose.
- "Check-list voyage diabète" generator: trip length, climate, flight or not → printable list of supplies to bring (cooling pouch, spare patches, wipes, letter from doctor reminder).
- Patch/pouch finder quiz: sensor model, activity, skin type → matching product.

**Aqualyx**
- Lab-water selector: application (cell culture, analysis, rinsing, formulation) → which water grade and volume fits, linking to product specs.
- Stock/usage calculator for labs: volume used per week → how many bottles per month, reorder date.
- Unit converter / spec table (mL, L, conductivity, resistivity).

**Novalyx**
- Only lab-side tools: molarity/molecular-weight converter, storage-conditions reference table, COA reading guide. All marked "For research use only".
- **Never**: reconstitution-to-dose, dosage, cycle or "protocol" calculators, or anything implying human or animal administration.

## Score each idea (1–5 per line)

Search demand · Fit with the buyer · Uniqueness (nothing good exists in French) · Path to a product · Build ease · Low maintenance · Link potential · Shareability.
32+ = build now; 24–31 = promising; under 24 = drop. Any compliance doubt = drop.

Check demand quickly: Google autocomplete and "Autres questions posées", TikTok search suggestions, questions customers already ask by email.

## MVP scope

Build one self-contained page (HTML/JS, no account, no saved data) that:
- asks for the minimum inputs, with sensible defaults;
- shows the result instantly, with a short explanation of the calculation;
- ends with one product suggestion and one optional action (e.g. "Recevoir la liste par email").
Skip accounts, history, design polish and extra features until the tool proves it gets used.

## Lead capture

Default: ungated (result shown immediately) with an optional "envoyez-moi le résultat / un rappel de réassort" email box. Gate only when the output is clearly worth an email. One field (email), explicit consent checkbox not pre-ticked, link to privacy policy (GDPR). For Glykéa, don't collect health details beyond what the calculation needs, and don't store the inputs unless the user asks for a reminder.

## SEO

- Target "calculateur …", "combien de … par mois", "check-list …", "convertisseur …" queries.
- Page: clear H1 with the keyword, the tool above the fold, then a short how-to and FAQ below (helps Google and AI answers understand it).
- Link to the tool from related product pages and articles; it is the easiest page to earn links from blogs, associations and forums.

## Measure

Track: tool uses, completions, clicks to products, add-to-cart and orders from the tool, emails collected, backlinks earned. Review after 30 and 90 days; improve or remove.

## Guardrails

- Results are arithmetic on the visitor's own numbers, with a line like "Indicatif, ne remplace pas l'avis de votre médecin ou pharmacien" on Glykéa tools.
- No medical, dosing or treatment advice; no human-use tools for Novalyx.
- No fake urgency in results ("stock bientôt épuisé" only if true).
