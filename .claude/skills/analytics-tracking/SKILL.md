---
name: analytics-tracking
description: Use when setting up or auditing analytics on the Novalyx, Aqualyx or Glykéa shops (GA4 e-commerce events view_item, add_to_cart, begin_checkout, purchase), checking if a metric is computed right, naming events, CNIL cookie consent, or building UTMs for TikTok and creators.
---

# Analytics tracking for the shops

Adapted from coreyhaines31/marketingskills `skills/analytics` (MIT licence, © Corey Haines), rewritten standalone for Novalyx / Aqualyx / Glykéa (e-commerce, France/EU). Answer the user in French unless asked otherwise.

Scope: what to measure on the sites, how to name it, how to tag links, consent, and how to compute numbers correctly. Sending conversions to ad platforms (Meta, TikTok, Google Ads) is conversion-tracking. Deciding which channel deserves credit is attribution.

## 1. Before anything: the questions

1. Which decisions will this data drive? (Which products to push, which TikTok/creator brings buyers, where people drop off.)
2. What exists today? (GA4 property? Vercel Analytics? A cookie banner? Payment provider dashboard?)
3. Stack: React on Vercel; how checkout works (own checkout, Stripe Checkout, other hosted page). A hosted checkout on another domain changes where `purchase` can fire.
4. Consent: is there a CNIL-compliant banner? (Section 6.)

Look at the code or the live site before asking, when you can.

## 2. Principles

- **Track for decisions.** Every event must answer a question. Fewer clean events beat many messy ones.
- **Consistent names**, documented in one tracking plan.
- **Compute, don't eyeball.** Totals, rates and deltas come from a spreadsheet or script over the raw rows, then are cross-checked a second way (e.g. GA4 revenue vs payment-provider revenue for the same dates).
- **Matching windows.** A rate divides numerator and denominator over the same closed period. Never divide a full month of ad spend by two weeks of orders. Orders from the last 2–3 days are incomplete (refunds, late events): mark them pending.
- **Findings vs causes.** "The TikTok link has no utm_source" is a finding. "That's why TikTok sales look low" is a hypothesis until data shows it; say what would confirm it.
- **Recommend against the goal** the user stated (more orders, better margin, a launch), not only what's easiest to set up.

## 3. GA4 e-commerce events (use Google's recommended names)

Use GA4's **recommended e-commerce event names exactly**, so the built-in monetisation reports work. Custom names won't fill those reports.

| Event | When it fires | Key parameters |
|---|---|---|
| `view_item_list` | Collection/category page shown | `item_list_name`, `items` |
| `select_item` | Product clicked from a list | `item_list_name`, `items` |
| `view_item` | Product page shown | `currency`, `value`, `items` |
| `add_to_cart` | Item actually added (cart state updated, not just button tap) | `currency`, `value`, `items` |
| `remove_from_cart` | Item removed | `currency`, `value`, `items` |
| `view_cart` | Cart opened | `currency`, `value`, `items` |
| `begin_checkout` | Checkout started | `currency`, `value`, `coupon`, `items` |
| `add_shipping_info` | Shipping method chosen | `shipping_tier` |
| `add_payment_info` | Payment step reached | `payment_type` |
| `purchase` | **Order confirmed** (payment succeeded) | `transaction_id`, `currency`, `value`, `tax`, `shipping`, `coupon`, `items` |
| `refund` | Order refunded | `transaction_id`, `value` |

`items` entries: `item_id` (SKU), `item_name`, `item_brand` (Novalyx / Aqualyx / Glykéa), `item_category`, `item_variant` (size/pack), `price`, `quantity`, `coupon`.

Rules:
- `currency: 'EUR'` always. Decide once whether `value` includes tax and shipping, write it in the plan, stick to it.
- `purchase` must carry a unique `transaction_id` (the order number). GA4 de-duplicates repeats of the same ID, which protects you against confirmation-page refreshes.
- Fire `purchase` from the confirmed-order moment: the confirmation page **only after** the order is verified, or server-side from the payment webhook (GA4 Measurement Protocol). Never on the "Payer" button tap.
- Clear the `items` array between events if you use a dataLayer (`ecommerce: null` push), or old items leak into the next event.
- Mark `purchase` as a key event in GA4 (and optionally `begin_checkout` for funnel views, not for ad bidding).

Example (gtag):

```javascript
gtag('event', 'add_to_cart', {
  currency: 'EUR',
  value: 14.90,
  items: [{ item_id: 'GLY-PATCH-30', item_name: 'Patchs de maintien capteur x30',
            item_brand: 'Glykéa', item_category: 'Patchs CGM', price: 14.90, quantity: 1 }]
});
```

### Other useful events (custom, object_action naming)

| Event | Why |
|---|---|
| `newsletter_signup` (or GA4's `sign_up` if it's an account) | Email list growth by source |
| `coa_downloaded` (Novalyx/Aqualyx certificate of analysis) | Trust content usage |
| `pro_quote_requested` (Aqualyx/Glykéa pro buyers) | B2B leads |
| `search` (recommended name, `search_term`) | What people look for and don't find |
| `promo_code_applied` (`coupon`) | Creator code usage on-site |

Naming: lowercase, underscores, specific (`coa_downloaded`, not `click`). Put context in parameters, not in the name. Keep provider names where they exist.

## 4. Tracking plan (deliverable)

```markdown
# Plan de tracking — [marque] — mis à jour le [date]
Outils : GA4 (+ GTM ou gtag direct), bannière cookies [nom]
Valeur : TTC / HT, livraison incluse oui/non

| Événement | Déclencheur | Paramètres | Clé ? | Notes |
|---|---|---|---|---|
| view_item | page produit affichée | currency, value, items | non | |
| purchase | commande confirmée (webhook paiement) | transaction_id, value, items, coupon | oui | dédup par transaction_id |

## Dimensions personnalisées
| Nom | Portée | Paramètre |
| brand | événement | item_brand |

## Canaux personnalisés (voir §5)
```

Three brands on separate domains: one GA4 property per brand is simplest to read. Use `item_brand` anyway, so exports stay clean.

## 5. UTMs (TikTok, creators, email)

Rules:
- **Lowercase, hyphens**, one spelling per source (`tiktok`, never `TikTok` or `tt`). GA4 treats different cases as different sources forever.
- **No personal data** in UTMs (no emails, names, phone numbers, customer IDs).
- Keep the allowed values in one sheet and build links from it.
- **Click the final link** before publishing: link-in-bio tools and shorteners sometimes drop parameters.

| Traffic | utm_source | utm_medium | utm_campaign | utm_content |
|---|---|---|---|---|
| Your own TikTok bio/link | `tiktok` | `social` | `bio` or `{theme}-{yyyy-mm}` | `{video-id}` if you change the link per video |
| TikTok ads | `tiktok` | `paid-social` | `{campaign}` | `{ad-name}` |
| Meta ads | `facebook` / `instagram` | `paid-social` | `{campaign}` | `{ad-name}` |
| Paid creator / partnership | `tiktok` (platform) | `creator` | `{creator-handle}` | `{post-date}` or video ID |
| Gifted creator (no fee) | platform | `creator` | `{creator-handle}-gifted` | post date |
| Email newsletter | `newsletter` | `email` | `{yyyy-mm-dd}-{topic}` | `{block}` (hero, footer) |
| Pro outreach (Aqualyx/Glykéa) | `outreach` | `email` | `{segment}-{yyyy-mm}` | |

- Use `creator` as medium for creator deals, not `social` (that mixes them with your organic posts).
- One link per creator placement, so each post is measurable.
- **GA4 custom channel group**: mediums like `creator` land in "Unassigned" by default. Create a channel group with one rule per medium (creator, paid-social, email, social).
- Many TikTok viewers don't click: they search your name later or type the URL. Pair every creator link with a **personal promo code** and a post-purchase "Comment nous avez-vous connus ?" question (see attribution).
- AI assistants (ChatGPT, Perplexity…) send some visits with a referrer you can group into an "Assistants IA" channel; treat it as a floor, most of that influence shows up as direct or branded search. See ai-seo.

## 6. Consent (CNIL, France) — required before GA4 fires

- Analytics and advertising cookies/trackers need **prior consent** in France. GA4 does not qualify for the CNIL "audience measurement" exemption in its standard setup, so treat it as consent-required.
- The banner must offer **"Tout refuser" as easily as "Tout accepter"** (same level, same effort), plus a way to customise and to change your mind later (a footer link). No pre-ticked boxes; scrolling is not consent; no cookie wall.
- Before consent: no GA4/ad tags drop cookies. Use **Google Consent Mode v2** with defaults denied (`analytics_storage`, `ad_storage`, `ad_user_data`, `ad_personalization`) and update after the choice. Check in the browser that nothing sets `_ga` before acceptance.
- CNIL guidance: keep the choice (including refusal) for a reasonable time, commonly around 6 months before asking again; tracker lifetime max 13 months; keep a proof of consent.
- Expect a share of visitors to refuse. Their data is gone and should be: don't present it as "lost data" to recover.
- Privacy policy must list the tools, purposes and transfers. GA4 data goes to Google (US): mention it.
- Settings: GA4 data retention set deliberately (2 or 14 months), Google Signals off unless needed, no PII in any parameter or URL.

**Glykéa specifically:** browsing and purchase data on a diabetes-supplies shop can reveal a health condition (GDPR "special category" data). Collect only what's needed, keep `item_name` factual (product, not condition), never send free-text fields or customer details to analytics, and think twice before enabling advertising features on this property.

## 7. Numbers that are easy to get wrong

**Conversion rate**: orders ÷ sessions (or users) for the same dates, same scope. Say which denominator.

**Revenue per visitor (RPV) by source** = net revenue from that source's visitors ÷ unique visitors from that source, same window, non-buyers included. Show it beside conversion rate:

| Source (illustratif, 30 jours) | Visiteurs | Acheteurs | Taux | CA net | RPV |
|---|---:|---:|---:|---:|---:|
| A | 1 000 | 50 | 5 % | 2 500 € | 2,50 € |
| B | 1 000 | 20 | 2 % | 4 000 € | 4,00 € |

B converts less but earns more per visitor. Before moving budget, check basket size, repeat orders, refunds and margin; RPV alone doesn't prove profit.

**Reconcile with the till**: GA4 revenue will be lower than the payment provider's (refusals, blockers, refunds). 10–30 % under is common; a sudden change in the gap is the signal to investigate. The order system is the source of truth for revenue.

## 8. Validation checklist

- [ ] Each event fires once, on the right moment (test on a phone and desktop)
- [ ] Parameters filled (currency, value, items, transaction_id)
- [ ] Nothing fires before consent; everything (allowed) fires after
- [ ] `purchase` appears once per real order, including after refreshing the confirmation page
- [ ] No PII in parameters or URLs
- [ ] Test order visible in GA4 DebugView (Admin → DebugView) within seconds

If a box fails: fix, retest in DebugView, rerun the whole list. Anything you could not test, list as "non vérifié".

## Guardrails

- **Novalyx**: analytics is fine, but event names, item names and categories stay neutral RUO lab vocabulary (no "dosage", "cure", "protocol", body goals). Most ad platforms forbid advertising these products; don't build ad audiences from Novalyx data on the assumption ads will run.
- **Aqualyx**: no medical/injection wording in item names or categories.
- **Glykéa**: supplies only; no health claims anywhere, including report labels shared with others; health-related data minimised (section 6).
- No data sending, account creation or installs on the user's behalf: give the steps and code, the user applies them.
- Don't invent benchmarks; label assumptions.

## Related skills

conversion-tracking (ad platform conversions, CAPI), attribution (who gets credit, surveys, creator codes), ab-testing (variant tracking), cro (using the funnel data), seo-audit (organic traffic), influencer-marketing (creator deals).
