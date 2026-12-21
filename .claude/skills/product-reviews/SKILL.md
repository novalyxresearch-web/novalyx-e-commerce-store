---
name: product-reviews
description: Use when collecting, moderating, displaying or marking up customer reviews and star ratings on the Novalyx, Aqualyx or Glykéa shops, asking buyers for a review, answering a negative review, or checking review pages against French/EU rules (verification notice, no fake or filtered reviews) and brand limits (RUO, no health claims).
---

# Product reviews & ratings

Adapted from `product-reviews-ratings` in finsilabs/awesome-ecommerce-skills (MIT licence). Rewritten for a custom React/Vite shop on Vercel (no Shopify/WooCommerce review apps), French/EU consumer law on online reviews and the three brands' legal limits. Works standalone. Pairs with `schema-markup` (JSON-LD), `emails` (review request email) and `rgpd-shop`.

## Ground rules (non-negotiable)
- **No fake reviews**: never write, buy, invent or "seed" reviews, never post reviews from staff, family or creators without saying so. Illegal in the EU (Omnibus Directive 2019/2161, Code de la consommation L121-4 21°–23°) and against Google policy.
- **No filtering by rating**: publish negative reviews too, unless they break the published moderation rules below. Don't ask for reviews only from happy customers ("review gating").
- **No reward for a positive review**. A small thank-you for *any* honest review is possible only if disclosed next to the reviews.
- **Verification notice (L111-7-2 and D111-17)**: next to the reviews, state clearly whether reviews are checked and how (e.g. "Avis vérifiés : seuls les clients ayant commandé le produit peuvent laisser un avis, via un lien personnel envoyé après la livraison"), the main moderation criteria, whether reviews can be rejected and why, and the publication order (date by default). Tell an author why their review was rejected.

## Brand limits on review content
| Brand | Can publish | Must remove or edit out (tell the author) |
|---|---|---|
| **Novalyx** (RUO peptides) | delivery speed, packaging, COA / lot match, purity documents, customer service | any human use, dosage, injection, body effect, weight loss, "results", before/after. Consider reviews on **service and documents only** (not "effects") — say so in the review form |
| **Aqualyx** (lab waters) | packaging, sterility documents, volumes, delivery | any injection or human-use mention |
| **Glykéa** (diabetes daily-care supplies) | product quality (needle feel, wipe moisture, patch hold, pouch cooling time), delivery | personal health details, glucose values, medical advice to others; never quote such a review in ads |
If a review breaks these rules, don't publish it as is; explain the reason to the author (allowed: "contenu médical ou d'usage non autorisé").

## Step 1 — Collect (verified buyers only)
1. After delivery (5–7 days after Colissimo shows "livré"), send one email with a **personal signed link**: `/avis?o=<order>&p=<product>&t=<HMAC>` where `t = HMAC-SHA256(order|product|email, REVIEW_SECRET)`. The secret lives in Vercel environment variables. The link proves a real purchase without an account.
2. One reminder max after 7 days. Only to customers who agreed to receive emails about their order; unsubscribe link in each email (see `emails`, `rgpd-shop`).
3. The form: stars 1–5, title, text, first name + initial, optional photo of the product (not of a person or a body). Checkbox to accept the publication rules.

## Step 2 — Store and moderate (custom shop)
The shop has no database yet; options in order of simplicity:
- **Start manual**: the form posts to a new `api/review.mjs` that checks the HMAC, then emails the review to the shop mailbox (reuse `api/_mail.mjs`). Moderate by hand and add approved reviews to a `src/reviews.json` file (like `src/veille.json`), committed and deployed.
- Later, a small key-value store or a hosted review service — ask before adding any new service.
Moderation: within 7 days, check the HMAC is valid, one review per order line, spam/insults/personal data, and the brand limits above. Keep a short log (date, decision, reason) for the verification notice. Apply `bot-protection` (honeypot, rate limit) to the endpoint.

## Step 3 — Display
- On the product page: average + count ("4,6/5 · 23 avis vérifiés"), the 5 most recent, then "voir plus". Show the date and "Achat vérifié".
- The verification notice (see Ground rules) next to or linked from the reviews.
- Reply publicly and politely to negative reviews with the fix; never argue about health or use.
- Below 3 reviews, show the reviews without an average.

## Step 4 — Google stars (JSON-LD)
- Add `aggregateRating` (ratingValue, reviewCount, bestRating 5) and a few `review` items in the Product JSON-LD **only from real reviews shown on that page**. Never hard-code a rating. Use `priceCurrency: "EUR"`.
- Google may not show stars for some health/regulated product categories; that's fine.
- Validate with Google's Rich Results Test (see `schema-markup`).

## Step 5 — Measure
Monthly: % of delivered orders that leave a review (3–8 % is normal), average rating per product, recurring complaints (fix product, photos or description), and conversion of pages with vs without reviews.

## Output
Reply in French: what to set up or fix, the exact texts (review request email, form rules, verification notice) in French, code changes with file names if asked, and which existing reviews must be edited or removed and why.
