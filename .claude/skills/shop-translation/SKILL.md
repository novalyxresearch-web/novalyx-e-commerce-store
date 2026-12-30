---
name: shop-translation
description: Use when translating, reviewing or updating the FR/EN/DE/NL texts of the Novalyx, Aqualyx or Glykéa shops (React/Vite) — product pages, CGV, Livraison, FAQ, chatbot, emails, cookie banner, consent boxes, ads or TikTok captions — or after any change to an English or French text, so the German and Dutch versions don't silently fall back to English or drift from the facts (prices, delays, 14-day withdrawal, RUO, no health claims).
---

<!-- Adapted from kostja94/marketing-skills, skill `translation` (content/translation/SKILL.md, v2.0.0),
     MIT License, Copyright (c) 2025 kostja94 — https://github.com/kostja94/marketing-skills
     Rewritten standalone for the founder's custom React/Vite shop on Vercel (FR/EN/DE/NL),
     French/EU consumer law and brand guardrails. No external files or installs needed. -->

# Shop translation (FR · EN · DE · NL)

Goal: every visitor reads the shop in their language, with **exactly the same facts** as the French version. A translation never changes a price, a delay, a legal right or a claim — and never adds one.

## 1. How the shop's languages work (read before touching anything)

In `src/App.jsx`:

- **FR and EN are written in the code**, usually as `FR ? "texte" : "text"` or via `TRANSLATIONS` / `t(lang, key)` and `PRODUCT_FR` / `tp()`.
- **DE and NL are not written in the components.** The page is rendered in English, then `useDomTranslate` replaces each displayed text node (and `placeholder`, `aria-label`, `title`, `alt`) using the dictionaries **`XL_DE`** and **`XL_NL`** at the end of the file.
- Dictionary keys are the **exact English text of one text node**, with every number replaced by `{#}` (`xlKey`), prices normalised to `{#}€`, percentages to `{#}%`, and product names to `{N}`.

Consequences — the three classic bugs:

1. **Stale key.** Someone edits the English sentence (even one word, or removes a sentence) → the old key no longer matches → **DE/NL visitors see English**. Nothing breaks visibly in FR.
2. **Missing key.** A new English text was added without a DE/NL entry → English shown.
3. **Split text node.** The dictionary matches one text node at a time. Anything that splits a sentence — `<b>`, `<a>`, `{variable}` in JSX, or `keepWords()` which wraps hyphenated words like *Île-de-France* in a `<span className="nw">` — produces several nodes, and the full-sentence key never matches. Either key each fragment, or keep the sentence in one node.

Also: in dev mode (`npm run dev`), React StrictMode re-runs effects, so the language saved in localStorage may be reset to FR on reload. To test DE/NL, click the language button after loading, don't rely on reload.

## 2. Before translating: lock the source

- Source of truth is the **French text** (the business is French, the CGV are French law). The English is the base of DE/NL.
- Note the facts that must stay identical: prices and currency format, quantities (kit = 10 vials), delays (24 h dispatch, delivery days per zone), **14-day withdrawal** and its exception for unsealed vials (L221-28 5°), 2-year conformity guarantee, transfer of risk on physical possession (L216-4), RUO statement, company identity (SIRET, address, email).
- If FR and EN already disagree, **stop and report the conflict** — never translate an EN text that contradicts the FR one.

## 3. Pick the treatment by content type

| Content | Treatment | Review level |
|---|---|---|
| UI labels, buttons, cart, errors | direct translation, short, consistent | check in the rendered page (length, wrapping on a phone) |
| Product pages, home, landing copy | localisation / light transcreation | native-level reading; no new promise |
| Ads, TikTok captions, emails | transcreation allowed | facts + brand guardrails check |
| CGV, Livraison, privacy, mentions légales, withdrawal info, consent checkboxes | **faithful translation, clause by clause** | numbers, articles, rights checked one by one; flag for a professional translator before relying on it |

Legal texts: keep the same numbering, the same articles (art. L221-18, etc.), the same parties and the same rights. Do **not** add a "the French version prevails" clause unless the founder decides it with advice. Mark the translation as a courtesy version if he wants.

Consent texts (newsletter checkbox, cookie banner, age/professional gate): must be **fully understandable in the visitor's language** — an English-only consent shown to a German visitor is weak consent under RGPD. Treat them as legal content.

## 4. Brand guardrails (apply in every language)

- **Novalyx (research peptides):** "For laboratory research use only — not for human or veterinary use" must keep the same strength in DE ("Nur für Laborforschung – nicht zur Anwendung am Menschen oder Tier") and NL ("Uitsluitend voor laboratoriumonderzoek – niet voor menselijk of diergeneeskundig gebruik"). Never translate into anything that sounds like dosing, effects, weight loss, injection advice or therapy. If the English source has such wording, fix the source first.
- **Glykéa (diabetes daily-care supplies):** no health or treatment claims in any language ("hilft bei Diabetes", "verbetert uw bloedsuiker" = forbidden). Describe the product and its use, not a health result.
- **Aqualyx (lab waters):** technical terms exact (bacteriostatic water = Bakteriostatisches Wasser / bacteriostatisch water; benzyl alcohol 0.9 % = Benzylalkohol / benzylalcohol). Lab use only where the source says so.
- No invented reviews, awards, urgency or scarcity in the translated copy.

## 5. Terminology (keep one list, reuse it)

Keep brand and product names untranslated (Novalyx Research, Aqualyx, Glykéa, GLP-3RT, product names in `PRODUCTS`). Suggested fixed terms:

| FR | EN | DE | NL |
|---|---|---|---|
| droit de rétractation | right of withdrawal | Widerrufsrecht | herroepingsrecht |
| garantie légale de conformité | legal guarantee of conformity | gesetzliche Gewährleistung (Konformitätsgarantie) | wettelijke conformiteitsgarantie |
| Conditions générales de vente | Terms and conditions of sale | Allgemeine Geschäftsbedingungen | Algemene verkoopvoorwaarden |
| certificat d'analyse (COA) | certificate of analysis (COA) | Analysezertifikat (COA) | analysecertificaat (COA) |
| lot | batch | Charge | partij / batch |
| flacon | vial | Fläschchen / Vial | flacon |
| livraison suivie | tracked delivery | Sendungsverfolgung | track & trace-levering |
| jours ouvrés | business days | Werktage | werkdagen |
| précommande | pre-order | Vorbestellung | voorbestelling |

Formal address: **Sie** in German, **u** in Dutch. Number formats: `12,50 €` in FR/DE/NL, `€12.50` in EN (the shop already handles this with `COMMA_LANGS`).

## 6. Workflow for any text change

1. Change FR and EN together, same facts.
2. Search `XL_DE` and `XL_NL` for the **old** English key (search a distinctive part of the sentence). Replace the key with the new English text (numbers as `{#}`) and update the DE/NL value. If there is no entry, add one in both dictionaries.
3. If the sentence contains `<b>`, a link, a variable, or a hyphenated word passed through `keepWords()`, add keys for each fragment as rendered, or restructure so the sentence is one text node.
4. Run the check in §7.
5. Commit with a message naming the texts changed in each language.

## 7. Checking for untranslated text (no paid tool)

Run the site locally (`npm install` then `npx vite`), then with Playwright (preinstalled in cloud sessions):

- For each route in `ROUTES` (home, catalogue, a product page, FAQ with each question opened, contact, livraison, cgv, confidentialite, mentions-legales, avertissement, payer-en-bitcoin) and also the cart drawer, the cookie banner and the age gate: set `sessionStorage.novalyx_gate = "1"`, load, click the language button (`aria-label` "English" / "Deutsch" / "Nederlands"), read `document.body.innerText`.
- Flag every DE or NL line that is **identical to the EN line** and contains several English words. Each one is a stale, missing or split key.
- Also compare numbers: every number in a DE/NL legal or shipping paragraph must appear in the FR paragraph.

Report: page, English text shown, cause (stale / missing / split), proposed dictionary entry. Don't publish a fix to legal pages without the founder's yes.

## 8. Quality gates before saying "done"

- No English left on DE/NL pages (except brand/product names and intended terms like COA).
- Prices, delays, percentages, article numbers identical to FR.
- Withdrawal 14 days + unsealed-vial exception + conformity guarantee present in every language that shows returns info.
- RUO line present and as strong in every language (Novalyx); no health claim (Glykéa).
- Text fits on a 375 px phone screen (German is ~30 % longer: check buttons, cart, headings).
- Consent and gate checkboxes fully translated.
