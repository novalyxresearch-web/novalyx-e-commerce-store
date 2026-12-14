---
name: launch
description: "Use when launching a new product, pack, collection, brand site or redesign for Novalyx, Aqualyx or Glykéa, or asking if it's ready: waitlist, pre-order, launch week plan, TikTok/email/creator channels, launch-day checks and full site QA before going live."
---

# Product & site launch (e-commerce)

Adapted from coreyhaines31/marketingskills `skills/launch` (MIT licence, © Corey Haines), including its launch-week and site-launch QA references, rewritten standalone for Novalyx Research, Aqualyx Lab Solutions and Glykéa (e-commerce, France/EU, sites on Vercel/React). SaaS content (Product Hunt, betas, in-app tours, changelogs) removed. Answer the user in French unless asked otherwise.

## 1. Context first

If a brand context doc exists (see **product-marketing**), read it. Then ask only what is missing:

1. What is launching: a new product/SKU, a pack or bundle, a new collection, a new brand site, a redesign or a platform change?
2. Target date, and is stock physically in hand (quantity, batch, COA/conformity documents)?
3. Audience you already own: email list size and engagement, TikTok followers and typical views, past customers.
4. Which channels are allowed for this product (see Guardrails: many ad platforms refuse Novalyx products, some restrict medical devices)?
5. Past launches: what sold, what flopped?

## 2. Readiness gate: is it worth launching now?

Two opposite failures: endless polishing ("one more photo, one more page") and launching something incomplete (no stock, missing documents, broken checkout). Aim for **Simple, Lovable, Complete** (idea from Jason Cohen):

- [ ] **Simple**: one clear product and one clear reason to buy it, said in one sentence.
- [ ] **Lovable**: a target buyer would choose it over what they use today (better price per unit, quality proof, convenience, delivery speed).
- [ ] **Complete**: stock in hand, product page finished (photos, specs, documents), checkout, shipping, returns and support ready.
- [ ] Still adding things to the scope? Stop and launch the complete core.

If a box fails, cut scope (fewer SKUs, one pack instead of three) rather than delay indefinitely.

## 3. Channels: owned, rented, borrowed

Everything should end in an **owned** channel (email list, site, customer base) because that's where repeat purchases happen.

| Type | Examples for these brands | Use it to |
|---|---|---|
| **Owned** | Email list, site, past customers, packaging inserts, WhatsApp/SMS opt-ins | Announce first, convert, bring back |
| **Rented** | TikTok, Instagram, YouTube Shorts, Google organic, marketplaces | Reach new people, send them to a waitlist or the product page |
| **Borrowed** | Creators, partner brands (see **co-marketing**), pharmacies, lab-supply newsletters, patient associations, press | Borrow trust and audience; capture emails |

Pick 1–2 rented and 1–2 borrowed channels the user can really run alone from a phone. Better to do TikTok + email well than six channels badly.

## 4. Five-phase launch (e-commerce version)

### Phase 1 — Private test
- Ship the product to 5–15 friendly customers or pros (at cost or free, clearly not in exchange for a positive review).
- Check packaging, delivery time, labels, instructions, documents, and how people describe it in their own words (gold for copy).

### Phase 2 — Waitlist / "Me prévenir"
- Product page live with "Me prévenir du lancement" email capture (explicit consent, purpose stated).
- Teaser content on TikTok: the problem, the making-of, packaging, quality checks. Every post points to the waitlist.
- Pre-orders only if the delivery date is known and stated on the page; French law requires a delivery date or deadline, and by default delivery within 30 days. Take payment only if you can honour that date.

### Phase 3 — Early access
- Open sales to the waitlist and existing customers 24–72 h before the public. A real early-access price or bonus is fine if true and time-boxed with a real end date.
- Watch for problems (checkout, stock sync, shipping labels) at small volume.

### Phase 4 — Public launch
- Announcement email, TikTok posts, creator posts going live, partner mentions, site banner, homepage spot.
- Everything links to one place: the product page or a launch hub page.

### Phase 5 — After launch (the part most shops skip)
- Post-purchase email with how to use/store the product (factual, no medical or human-use instructions where forbidden), and a review request 5–10 days after delivery.
- Re-announce in the next newsletter for people who missed it.
- Add the product to category pages, bundles, "frequently bought together", comparison pages (see **competitors**).
- Reorder reminders timed on consumption (see **repeat-purchase**).
- Write down what worked in the brand context doc's Learnings.

## 5. Launch week plan (when several things are ready)

Use a launch week only when there are several real things to show to the same audience (e.g. new Glykéa range: patches + new wipes format + cooling pouch colours). One product = one launch day; don't stretch it into five thin posts.

**Build one hub**: a stable page (or the collection page) with the theme, dated schedule (Paris time), what is available today, links to each product, and one next action. Label clearly what is pre-order, limited batch or available now. Every daily post, email and partner mention links back to it. Keep it live afterwards as a recap. Use consistent UTM tags (see **analytics-tracking**).

**Illustrative five-day shape** (adapt to what is actually ready):

| Day | Theme | Proof and next action |
|---|---|---|
| 1 | The customer problem + the main product | Real photos/video; buy or join waitlist |
| 2 | Detail and quality | Specs, materials, lab documents/COA, how it's made; see the product page |
| 3 | Bundle or pack logic | Price per unit, what's inside; build your pack |
| 4 | Real customer use | Permissioned quote or video from Phase 1 testers; read reviews |
| 5 | Recap + FAQ | All links, answers to questions received; last call only if a real offer ends |

For each day write down: owner (usually the founder), asset ready (yes/no), posts/emails drafted, when support will be checked, and a stop condition (e.g. checkout errors, stock mismatch → pause the next day's promotion).

## 6. Launch-day checklist

Run it for the main launch and for each launch-week drop. An unknown critical item is a go/no-go decision, not a pass.

**Before announcing**
- [ ] Product page, price, stock, variants, images and documents correct on mobile.
- [ ] Full test order on phone: add to cart → checkout → payment → confirmation email → order appears in back office. Then refund it.
- [ ] Discount or early-access code tested (and expires when it should).
- [ ] Shipping rates and delivery promises correct; enough packaging and labels.
- [ ] Support ready: FAQ written, contact email/WhatsApp checked at set times, reply template for "where is my order".
- [ ] Rollback known: on Vercel you can promote the previous deployment from the dashboard; know where that button is before you need it.
- [ ] Proof queue ready: only real, permissioned quotes and photos, with their source. Never fabricate reviews or numbers.
- [ ] Scheduled posts and emails reviewed: time zone, links with UTM, ability to pause.

**During**
- [ ] Check the page is live before each post/email goes out.
- [ ] Watch orders, payment errors and messages every few hours; compare with a normal day.
- [ ] If the stop condition is hit, pause the next promotion, fix, and tell customers honestly.

**Close the day**
- [ ] Answer open messages; note repeated questions for the FAQ/product page.
- [ ] Update the hub with real availability (sold out = say so).
- [ ] Record orders, revenue, new emails, by source. Judge repeat purchases later, once the reorder window has passed.

## 7. Site QA checklist (new site, redesign, migration, big new section)

Run in three passes: before the switch, at the switch, and during the first two weeks.

### Before the switch
**Content and legal (France)**
- [ ] Every planned page exists with final copy (no "lorem ipsum", test prices, placeholder images).
- [ ] No broken internal links or missing images (crawl the preview deployment).
- [ ] Mentions légales, CGV (incl. 14-day withdrawal right and the withdrawal form, or the exception that applies), privacy policy, cookie policy, contact details, and the consumer mediator (médiateur de la consommation) are present and current.
- [ ] Prices shown TTC, shipping costs and delivery times visible before payment; order button worded as an obligation to pay (e.g. "Commander avec obligation de paiement" or equivalent).
- [ ] Brand-specific mentions: Novalyx RUO disclaimers on every product page and at checkout; Aqualyx lab/professional use; Glykéa no health claims.

**Forms and conversions**
- [ ] Every form tested (contact, waitlist, newsletter): submission reaches the right inbox/tool, confirmation shows, spam protection doesn't block real people.
- [ ] Purchase tracking fires on the confirmed order, not the button click (see **conversion-tracking**).
- [ ] Analytics installed once, on all pages; your own visits filtered.
- [ ] Cookie banner: refusing is as easy as accepting (CNIL), and tags wait for consent.

**SEO**
- [ ] Unique title, meta description and one H1 per page.
- [ ] Canonical tags point to the production domain, not the Vercel preview URL.
- [ ] Preview/staging is noindex or protected, and production is **not** noindex (the most common launch-day SEO mistake).
- [ ] robots.txt allows the pages to index; XML sitemap lists production URLs.
- [ ] Structured data (Product, Offer, Organization) validates (see **schema-markup**).
- [ ] Migration: redirect map from every old URL to its new equivalent, tested on a sample (see **site-architecture**).
- [ ] Multilingual: hreflang consistent if FR/EN versions exist (see **seo-audit**).

**Performance and access**
- [ ] Fast on mobile on product and category templates (Core Web Vitals acceptable).
- [ ] Works on iPhone Safari, Android Chrome and inside the TikTok/Instagram in-app browsers.
- [ ] Images have alt text, forms have labels, keyboard navigation works (see **web-design-guidelines**).
- [ ] Sharing a URL shows the right image and title (Open Graph).

**Rollback**
- [ ] The previous deployment can be promoted back, and the user knows how.
- [ ] If DNS changes: lower the TTL a day ahead.

### At the switch
- [ ] Redirects deployed at the same moment as the new site.
- [ ] HTTPS on both www and the bare domain, one redirecting to the other.
- [ ] Top 10 pages by traffic: right content, title, canonical, status 200.
- [ ] One real order and one real form submission go through end to end.
- [ ] Sitemap submitted in Google Search Console and Bing Webmaster Tools.
- [ ] Re-check production is not noindex.

### First two weeks
- [ ] Search Console coverage and 404s daily in week 1, weekly after; add missing redirects.
- [ ] Compare traffic, conversion rate and orders page by page with the period before.
- [ ] If ads run, confirm conversions still arrive in each platform.
- [ ] Fix internal links still pointing at redirected URLs.
- [ ] Collect bugs reported by customers and decide what is urgent.

## 8. Sizing the communication

| Update | Treatment |
|---|---|
| Major (new product line, new site) | Full plan: waitlist, early access, launch day or week, email + TikTok + borrowed channels |
| Medium (new pack size, new colour, faster shipping) | One email to relevant customers, 1–3 posts, site banner |
| Minor (new photos, small fixes) | Update the page; mention in the next newsletter if useful |

Stagger announcements rather than shipping everything on one day; each is a reason to post and email.

## Guardrails

- **Novalyx (RUO)**: launch content never implies human use, dosing, protocols, health, fitness, anti-aging or before/after. Meta, TikTok ads and Google Ads generally refuse these products (and organic accounts can be restricted): say so honestly and plan on owned channels, SEO and B2B outreach. Lab documents (COA, HPLC) are the proof, not testimonials about effects.
- **Aqualyx**: lab/professional water; no medical or injection claims in any launch asset.
- **Glykéa**: supplies, not treatment; no claims about blood sugar, dosing or health outcomes, no medical advice. Advertising of some medical devices to the public is restricted in France (notably reimbursed ones): check before paid promotion.
- No fake scarcity or countdowns ("plus que 3 en stock" only if true; deadlines only if real). No fabricated reviews, testimonials or launch numbers. Testers who got free products must not be presented as independent reviewers without disclosure; creators must label paid content ("Publicité" / "Collaboration commerciale").
- Email/SMS only with consent (or the existing-customer soft opt-in), unsubscribe always.
- No legal advice: legal items are a checklist to verify, not a guarantee of compliance.

## Related skills

**product-marketing** (brand context), **copywriting** (launch copy), **emails** and **sms-whatsapp** (sequences), **social** and **content-strategy** (TikTok plan), **influencer-marketing** and **co-marketing** (borrowed channels), **paid-ads** (only where allowed), **offers** and **pricing** (launch offer), **cro** (product page), **analytics-tracking** and **conversion-tracking**, **seo-audit**, **schema-markup**, **site-architecture**, **web-design-guidelines**, **competitors**, **repeat-purchase**.
