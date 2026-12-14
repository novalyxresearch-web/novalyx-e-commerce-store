---
name: ab-testing
description: "Use when planning, running or reading an A/B test on a Novalyx, Aqualyx or Glykéa shop page, offer, email or ad (is the result real, can we stop, which version won, is it even worth testing with small-shop traffic): hypotheses, sample size, duration, backlog."
---

# A/B testing for a small e-commerce shop

Adapted from coreyhaines31/marketingskills `skills/ab-testing` (MIT licence, © Corey Haines), rewritten standalone for Novalyx / Aqualyx / Glykéa. Answer the user in French unless asked otherwise.

The user is a solo founder running three small shops from a phone. The most useful thing this skill does is often to say **"you don't have the traffic for this test, here is what to do instead"**. Be honest about that before designing anything.

## 1. First questions (ask only what you can't infer)

1. Which brand and which page/element (product page, cart, checkout, email subject, TikTok ad)?
2. What change, and why (data, customer feedback, a hunch)?
3. Baseline: visitors per week on that page, and the conversion rate of the metric you would judge on (purchase, add_to_cart, email click).
4. Smallest lift worth detecting (for example "+20 % of orders or it's not worth the effort").
5. How the split would run (site code on Vercel, an A/B tool, email tool's built-in split, TikTok/Meta split test).

## 2. Core principles

- **Hypothesis first.** "Let's see what happens" is not a test.
- **One meaningful change per test**, bold enough to be detectable. Small shops cannot detect tiny effects.
- **Decide sample size and duration before starting**, then don't stop early because it "looks good".
- **One primary metric** tied to money (orders, revenue per visitor), a few secondary metrics, and guardrails that must not get worse (refunds, average order value, complaints).

### Hypothesis template

```
Parce que [observation / donnée],
nous pensons que [changement]
va provoquer [effet attendu]
chez [audience].
Nous le saurons quand [métrique] bouge de [X] sur [durée].
```

Weak: "Changer la couleur du bouton pourrait aider."
Strong: "Parce que 4 clientes sur 10 demandent par message si les patchs CGM tiennent sous la douche, nous pensons qu'ajouter une ligne 'résistant à l'eau, testé 7 jours' près du bouton augmentera l'ajout au panier de 20 %+ chez les visiteurs mobiles."

## 3. Can you even test this? Sample size

Per variant, 95 % confidence (two-sided), 80 % power. Lift is relative (3 % → 3.6 % = +20 %).

| Baseline rate | +10 % lift | +20 % lift | +50 % lift |
|---|---|---|---|
| 1 % | ~160 000 | ~43 000 | ~7 700 |
| 3 % | ~53 000 | ~14 000 | ~2 500 |
| 5 % | ~31 000 | ~8 200 | ~1 500 |
| 10 % | ~15 000 | ~3 800 | ~690 |

Quick mental formula (same assumptions): **n per variant ≈ 16 × p × (1 − p) / (p × lift)²**, where p is the baseline rate and lift the relative change. It gives the right order of magnitude; use a proper calculator (e.g. Evan Miller's sample size calculator) for the real plan.

**Duration = (n per variant × number of variants) ÷ weekly visitors on that page.** Round up to full weeks (weekday/weekend behaviour differs). Prefer 2–4 weeks; beyond ~6 weeks cookies expire, seasons change and the result gets muddy.

Worked example: a Glykéa product page gets 1 200 visitors/week and converts 2 % to purchase. Detecting +20 % needs ~20 000 per variant → ~33 weeks. **Not testable on purchases.** Say so plainly.

### What to do when traffic is too low (the usual case)

1. **Test a higher-rate metric closer to the change**: add_to_cart or click on "Ajouter au panier" (often 8–15 %) instead of purchase. Accept that it is a proxy and keep purchases as a guardrail.
2. **Test bigger, bolder changes** (new offer structure, new hero image, new page order) that could plausibly move things by 30–50 %.
3. **Pool traffic**: test a site-wide element (shipping message in the header, cart reassurance block) instead of one product page.
4. **Test where volume is**: email subject lines on the full list, TikTok/Meta creative split tests (the platform has the volume; you pay for it).
5. **Ship and watch (directional, not proof)**: if the change is low-risk and well-argued, ship it and compare matched periods before/after, noting promos, seasons and ad changes. Label it "lecture indicative", never "test gagnant".
6. **Qualitative check instead**: 5 people (customers, friends in the target) look at both versions and say what they understand. Catches confusion fast; it does not measure conversion.

## 4. Metrics

| Type | Examples for these shops |
|---|---|
| Primary | Purchase conversion rate, revenue per visitor, add_to_cart rate (if traffic is low) |
| Secondary | Click on product images, scroll to reviews, pack chosen, checkout starts |
| Guardrail | Refund/return rate, average order value, customer messages asking the same question, unsubscribe rate (email) |

**Opt-in elements** (a video, a size/quantity finder, an FAQ accordion): only some visitors interact, so a test on overall conversion is mostly noise. Either compare only visitors who reached the trigger point in both arms (e.g. the video came into view; not "clicked", since the variant can change who clicks), or ship the better version and compare engagement directionally.

## 5. What to test (by brand)

| Area | Ideas |
|---|---|
| Product page | Main photo (product alone vs in use), order of info (specs before price or after), shipping/returns line near the button, pack options (x1 / x3 / x6) |
| Trust | Placement of real reviews, certificate of analysis link (Novalyx, Aqualyx), "expédié depuis la France en 24 h" if true |
| Cart / checkout | Free-shipping threshold message, fewer fields, payment logos |
| Email | Subject lines, send time, one offer vs no offer |
| Ads (TikTok/Meta) | Hook in the first 2 seconds, creator vs founder face, demo vs explanation |

**Pricing tests:** showing different prices to different people for the same product at the same time is risky under French consumer law (price display and misleading-practice rules) and damages trust if noticed. Prefer testing **pack structure, bundles or shipping thresholds**, or change the price for everyone and compare periods. See the pricing and offers skills.

## 6. Running the test

**Split**: 50/50 by default. 80/20 if the variant is risky. The same visitor must always see the same version (sticky assignment by cookie or ID; needs analytics consent rules respected, see analytics-tracking).

**How to split on the user's stack (Vercel/React)**: a server-side split (edge middleware assigning a variant before render) avoids flicker; a client-side tool is quicker but can flash the original. Email tools and ad platforms have built-in splits. Explain options, don't install anything.

**Pre-launch checklist**
- [ ] Hypothesis written
- [ ] Primary metric, guardrails and stopping rule written
- [ ] Sample size and end date computed
- [ ] Both versions checked on a phone (most traffic is mobile/TikTok)
- [ ] Tracking verified: variant ID recorded with view_item / add_to_cart / purchase
- [ ] No promo, price change or big ad push planned during the test (or noted)

**During the test**
- Check weekly for bugs and guardrails only. Don't call a winner early.
- Stop early only if a guardrail is clearly broken (checkout bug, refund spike).
- Log everything external with dates: a TikTok video going viral, a creator post, a promo email, an ad setting change. Any of these shifts who arrives on the page.
- Don't change variants or add a new traffic source mid-test.

## 7. Reading the result

Checklist:
1. Planned sample reached? If not, the result is preliminary.
2. Effect size and **confidence interval**, not only "significant yes/no".
3. Is the effect big enough to matter in euros?
4. Secondary metrics consistent? Guardrails OK?
5. Mobile vs desktop, new vs returning: look, but label unplanned segment findings as exploratory.

What a p-value means: the probability, assuming no real difference and the test's assumptions, of seeing a gap at least this large. It is **not** "the chance the variant is better". A platform's "95 % chance to win" score is a different (often Bayesian) quantity; don't translate it into a p-value.

| Result | Conclusion |
|---|---|
| Clear winner | Check effect size, interval and guardrails, then ship |
| Clear loser | Keep the original, write down why it may have failed |
| No difference | Report the interval (it may still allow a real gain or loss). Do not extend a finished test until it "becomes significant". Pick a bolder change next |
| Mixed | Check data quality first; treat surprises as hypotheses for a new test |

## 8. Backlog and rhythm (solo version)

- Keep a simple list (note on phone or sheet): idea, source (review, customer message, analytics drop-off), ICE score.
- **ICE** = (Impact + Confidence + Ease) / 3, each scored 1–10. Confidence comes from evidence, not gut.
- Realistic pace for a solo shop: **1 test at a time per brand, often 1 per month**. Better one clean test than three overlapping ones on the same page.
- Good idea sources: customer messages and reviews (customer-research), funnel drop-offs (analytics-tracking), CRO audits (cro).

### Test log template

```
## [Nom du test] — [marque]
Dates : [début → fin]
Hypothèse : ...
Variantes : A = ..., B = ... (captures)
Échantillon : [n par variante]
Résultat : [gagnant / perdant / non concluant] — [métrique] [+/−X %] (IC 95 % : [..]), p = [..]
Garde-fous : ...
Événements externes notés : ...
Pourquoi : ...
Leçon réutilisable : ...
Décision : [déployé / abandonné / à retester]
```

## 9. Common mistakes

- Testing a tiny change on tiny traffic, then reading noise as a result.
- Stopping the day it "turns green".
- Changing two things and not knowing which worked.
- Running a test during a sale or a viral spike without noting it.
- Cherry-picking a segment after the fact.

## Guardrails

- Never create fake urgency, fake stock counters, fake "X personnes regardent" or fake reviews as a variant. Real numbers only.
- **Novalyx**: every variant stays Research Use Only. No variant may add human-use, dosing, health, fitness or anti-aging wording, or before/after imagery, even "just to test".
- **Aqualyx**: no medical or injection claims in any variant; audience is labs and professionals.
- **Glykéa**: supplies, not treatment. No variant may claim effects on blood sugar, dosing or health outcomes, or give medical advice.
- Tests that use cookies/IDs to assign variants follow the same consent rules as analytics (CNIL); see analytics-tracking.
- Don't invent baselines or results: if the user hasn't given traffic numbers, ask or give ranges labelled as assumptions.

## Related skills

cro (what to test), analytics-tracking (measuring it), offers and pricing (offer/pack tests), ad-creative and paid-ads (ad split tests), emails (email tests), customer-research (where hypotheses come from).
