---
name: attribution
description: "Use when working out which channel really drives sales for Novalyx, Aqualyx or Glykéa (TikTok, creators, email, ads, word of mouth), which numbers to trust when platforms disagree, creator promo codes, or the post-purchase survey 'Comment nous avez-vous connus ?'."
---

# Attribution (which effort brought the sale?)

Adapted from coreyhaines31/marketingskills `skills/attribution` (MIT licence, © Corey Haines), rewritten standalone for Novalyx / Aqualyx / Glykéa (small e-commerce shops, France/EU). SaaS, CRM and B2B-pipeline parts were removed. Answer the user in French unless asked otherwise.

The question: **"Is TikTok / this creator / email / ads actually bringing orders, and how much should I keep spending (money or time) on it?"**

Start from the shop's real revenue, then explain where it came from. Never the other way round.

## 1. Set expectations

- **Attribution is a strong hint, not truth.** Cookies expire, people watch a TikTok on the phone and buy later on a laptop, refuse cookies, or hear about you from a friend.
- **Every model is an opinion.** First-touch credits discovery; last-touch credits the final click. Both are wrong in opposite directions.
- **The platforms' totals add up to more than your real sales.** Meta, TikTok and Google each claim the same order with their own window and view-through rules. Count real orders once (from the shop), then explain the credit separately.

When the user wants "the one true number": "Je peux te donner un chiffre cohérent et défendable, et une lecture fiable de ce qui monte ou baisse. Une vérité unique au centime n'existe pas ; voici comment on décide quand même."

## 2. Source of truth: the shop

1. **Orders and net revenue come from the shop/payment system** (orders paid, minus refunds), for a stated period and time zone. Example label: "87 commandes, 2 940 € net, boutique Glykéa, 1–30 nov., heure de Paris".
2. Everything else (GA4, Meta, TikTok, Google Ads, survey, promo codes) only explains **where** those orders came from. None of them may redefine **how many**.
3. **Never sum platform-reported conversions.** If TikTok and Meta both claim an order, it's one order with two claimants.

Normalise before comparing two sources: same currency, same treatment of tax/shipping/refunds, same time zone and day boundaries, same matching key (order ID), same status definition (paid vs placed).

## 3. The signals a small shop actually has

| Signal | What it sees well | Its bias |
|---|---|---|
| **Shop orders** | The real count and revenue | No source by itself |
| **GA4 (with UTMs)** | Clicks from tagged links, last non-direct source | Loses refusers, cross-device, in-app browsers; dumps unknowns into "direct" |
| **Ad platforms** (Meta, TikTok, Google) | Their own clicks and views | Over-claim themselves (view-through, long windows), don't deduct refunds the same way |
| **Creator promo codes** | Buyers who saw a specific creator, even without clicking | Codes leak to coupon sites; some fans forget the code; others use it who'd have bought anyway |
| **Post-purchase survey** | Word of mouth, TikTok views without clicks, pharmacist/lab recommendation | Recall bias: people name the memorable touch |
| **Pro buyer conversations** (Aqualyx/Glykéa B2B) | Who referred them, which email/salon | Small numbers, manual notes |

For a shop at this size, the best setup is: **clean UTMs + last non-direct in GA4 + creator codes + a post-purchase survey**, read side by side against shop revenue. Fancy models (data-driven attribution, marketing mix models) need far more volume than these shops have: data-driven models typically want hundreds of conversions a month per channel; mix models want 2–3 years of weekly data with budget variation. Mention them only to explain why not yet.

## 4. The post-purchase survey: « Comment nous avez-vous connus ? »

The most useful attribution tool for TikTok-heavy, word-of-mouth shops.

- **Where**: on the order confirmation page (or in the confirmation email), one question, optional, 5 seconds. Ask at the moment of purchase, when memory is fresh.
- **Wording**: « Comment nous avez-vous connus ? »
- **Options** (randomise order except "Autre"):
  - TikTok (une vidéo de la marque)
  - TikTok (un·e créateur·rice) → optional « Qui ? » free text
  - Instagram / Facebook
  - Recherche Google
  - Un·e ami·e ou un proche
  - Pharmacien·ne / professionnel·le (Glykéa) · Collègue / labo (Aqualyx, Novalyx)
  - E-mail / newsletter
  - Assistant IA (ChatGPT, etc.)
  - Autre : ______
- Keep a free-text "Autre" and read it monthly: new channels show up there first.
- **Privacy**: the answer is attached to the order, not to a profile for advertising; mention it in the privacy policy; no mandatory field. **Glykéa**: don't add questions about the person's condition, treatment or diagnosis here. Not needed for attribution, and it would be health data.
- **Reading it**: survey share is evidence of awareness, not a credit percentage. "30 % disent TikTok" means TikTok matters a lot for discovery, not that TikTok earned exactly 30 % of revenue. Compare with UTM and code data before moving money.

## 5. Creator promo codes

- **One personal code per creator** (e.g. `LEA10`), plus their own UTM link (see analytics-tracking: `utm_medium=creator`, `utm_campaign={handle}`).
- Track per creator: orders with code, net revenue, new vs returning customers, discount cost, refunds.
- Codes **leak** (coupon sites, browser extensions applying codes at checkout). Signs: orders with the code but no creator traffic, from search or direct, steady even when the creator hasn't posted. Options: rotate codes, limit per-customer use, compare with the survey answer "un·e créateur·rice: [nom]".
- Code credit is **last-touch-ish**: some buyers would have bought anyway. Before scaling a creator, check: new customers share, and whether total shop orders rose during their posting window (section 7).
- Creators must disclose paid partnerships clearly (French influencer law of June 2023: "publicité" / "collaboration commerciale"). Health-related products have extra limits; see influencer-marketing.

## 6. Models (concepts, computed yourself if needed)

| Model | Rule | Lies by |
|---|---|---|
| First-touch | 100 % to the first known touch | Ignoring what closed the sale |
| Last-touch | 100 % to the last touch | Over-crediting branded search, direct, email, retargeting |
| Last non-direct | Last touch, skipping direct | Still single-touch |
| Linear / time-decay / position-based | Split by rule | Arbitrary splits presented as fact |
| Data-driven | Modelled by the platform | Needs volume; a black box; collapses toward last-click when data is thin |

Note: Google Ads and GA4 only offer **data-driven** and **last-click** as reporting models today (the rule-based ones were retired in 2023). For these shops, read **GA4 last non-direct + survey + codes side by side**; the gap between them is the insight.

## 7. Testing if a channel causes sales (incrementality, small-shop version)

Rigorous holdout tests need volume, but rough versions help:
- **On/off**: pause a channel (e.g. retargeting ads) for 2–3 weeks, keep everything else stable, compare total shop orders to the previous and following periods. Note seasonality and promos.
- **Creator burst**: compare total orders (not just code orders) in the 7 days after a creator post vs comparable weeks without one.
- **Geo split** (only with ad spend and enough orders): run ads in some French regions and not others, compare.
- These are directional reads, not proofs. Say so. Use ab-testing logic for sample size when possible.

## 8. Blind spots

- **Direct**: typed URLs, bookmarks, but also in-app TikTok/Instagram browsers stripping referrers, links shared in DMs, cookie refusals. A big "direct" share is often working word of mouth or social that tracking misses.
- **Branded search**: people saw a TikTok and then googled "Glykéa". Last-click gives the credit to Google. Separate brand-name searches from generic ones.
- **Dark social**: WhatsApp, Messenger, Discord, forums, pharmacist recommendations. Only the survey sees them.
- **AI assistants**: they recommend and the visit arrives as direct or branded search. See ai-seo.

When direct and branded search dominate, the likely story is a top of funnel that works but hides. Confirm with the survey and an on/off read before concluding anything.

## 9. Reconciliation readout (deliverable)

```markdown
# Lecture attribution — [marque] — [période, fuseau]

## La décision à prendre
[ex. continuer à payer la créatrice X ? relancer les pubs TikTok ?]

## Vérité terrain
[N commandes, CA net, source boutique, dates]

## Ce que dit chaque source
| Canal | GA4 (dernier clic non direct) | Plateforme pub | Codes promo | Sondage | Notre lecture |
|---|---|---|---|---|---|
| TikTok organique | 18 cmd | – | – | 31 % | sous-estimé par GA4 |
| Créatrice X | 6 cmd | – | 14 cmd (code) | 9 % | réel, une partie du code fuit ? |
[Chiffres non additionnés. Chaque chiffre avec sa source et ses dates.]

## Confiance et angles morts
[Ce qu'on ne voit pas, taille du "direct", consentement refusé]

## Recommandation
[Décision + niveau de confiance + le test simple qui trancherait]
```

## 10. Spend decisions

Judge a paid channel or creator on: net revenue it plausibly drove (range, not point), **margin** after product, shipping, discount and fees, share of **new** customers, and repeat orders later (see repeat-purchase). A channel with a lower platform ROAS but many new customers who reorder can be the better one.

## Guardrails

- **Novalyx**: most ad platforms and many creator partnerships are off-limits for research peptides; don't plan creator codes or influencer attribution that would require human-use content. Attribution here is mostly organic, search and B2B referrals.
- **Aqualyx**: lab/pro audience; no medical or injection claims in survey options, codes or creator briefs.
- **Glykéa**: supplies, not treatment; no survey questions about health; no claims on blood sugar or outcomes in creator content you measure.
- No fake numbers: if data is missing, give ranges labelled as assumptions. No sending data or creating accounts on the user's behalf.

## Related skills

analytics-tracking (UTMs, GA4 events), conversion-tracking (pixels, CAPI, Events API), influencer-marketing (creator deals), paid-ads (budget moves), ab-testing (testing rigor), customer-research (deeper "why did you buy" interviews), ai-seo (AI assistant blind spot).
