---
name: customer-segments
description: Use when sorting Novalyx, Aqualyx or Glykéa customers into groups (new, loyal, at risk, lost, best customers) from an order export, working out what a customer is worth over time (CLV) and how much can be spent to win one (CAC ceiling), or deciding which group gets which email, offer or ad exclusion, within GDPR and Glykéa health-data limits.
---

# Customer segments & lifetime value

Adapted from `customer-segmentation` and `customer-lifetime-value` in finsilabs/awesome-ecommerce-skills (MIT licence), merged into one skill. Rewritten for a small custom shop (orders come from Stripe, BTCPay and bank transfers, not from Shopify/Klaviyo), with French/EU GDPR rules and the three brands' limits. Klaviyo, Metorik, SQL warehouse and BG/NBD model parts removed: at this size a spreadsheet or a short Python script on a CSV export is enough. Works standalone.

## Goal
Know who the customers are by behaviour, what each group is worth in **margin** (not revenue), and do one concrete action per group. Small numbers: say when a group has fewer than ~20 people and the conclusion is only indicative.

## Step 1 — Get the data (export, not live access)
Build one table: `order_id, date, email (or customer id), brand, products, quantity, amount paid excl. shipping, payment method, status`.
- Sources: Stripe export (Payments → Export), BTCPay invoices export (status Settled only), bank-transfer orders that were actually credited, B2B invoices.
- Keep only paid orders; remove refunded, cancelled, test orders (the founder's own test addresses) and unpaid "virement" orders.
- Merge the same customer across sources by lower-cased trimmed email.
- Work on the export in the session; do not commit it to the repo, do not paste emails in replies, delete working copies after the analysis.

## Step 2 — RFM with thresholds based on the buying cycle
Fixed thresholds from US fashion shops (60/90/180 days) are wrong here. Set them from how fast each product is used up:
- **Glykéa** consumables (syringes, wipes, patches): estimate the normal reorder cycle from the data (median days between 2 orders of the same customer) or from pack size ÷ typical daily use stated on the product. Example: cycle ≈ 30 days.
- **Aqualyx** waters and **Novalyx** research products: labs reorder per project; take the median gap between orders.
Then, with C = the cycle in days:

| Segment | Rule (adapt C per brand) | Action |
|---|---|---|
| New | 1 order, last order < C | Post-purchase email, how to reorder, review request (`emails`, `product-reviews`) |
| Active / loyal | ≥ 2 orders, last order < 1.5 C | Reorder reminder at the right time, pack or subscription offer (`repeat-purchase`, `bundles-cross-sell`) |
| Best customers | top 20 % by margin AND ≥ 3 orders AND last order < 1.5 C | Thank-you, early access, referral invite (`referrals`); no discount needed |
| At risk | ≥ 2 orders, last order between 1.5 C and 3 C | Reminder + help, small honest incentive (free shipping) |
| Lost | last order > 3 C | One win-back message, then stop; remove from regular sends |
| One-time, gone | 1 order, last order > 2 C | One reminder, then newsletter only |
| Subscribers never bought | opted-in, 0 orders | Welcome series (`emails`, `lead-magnets`) |

Scores (optional): R, F, M each 1–5 by quintile; with fewer than ~100 customers use the simple table above instead of quintiles. Use the **median** order value, not the mean, so one big B2B order does not distort everything. Separate B2B buyers (labs, pharmacies, distributors) from consumers: different cycle, different actions (`b2b-wholesale`, `cold-email`).

## Step 3 — Lifetime value on margin
- Contribution margin per order = amount paid − product cost (landed) − payment fees − packaging − shipping not paid by the customer − promo discount. Use `profit-margin-analysis` for the real numbers.
- Simple CLV (per brand or per acquisition channel): `median margin per order × orders per year × expected years as a customer`. Expected years: start with 1–2 years; correct with real retention after 6–12 months.
- Per customer (≥ 2 orders): orders per year = 365 ÷ average days between orders; if the last order is older than 2 C, halve the projection.
- Never compute CLV on revenue alone and never include refunded orders.

## Step 4 — CAC ceiling per channel
- Maximum cost to acquire a customer = CLV in margin × safety factor (0.3–0.5 while data is thin). Example: CLV margin 60 € → spend at most 18–30 € to win one customer.
- Compare with the real cost per first order by channel (TikTok, creators, ads, SEO) from `attribution`. Above the ceiling: fix the offer, the page or the reorder flow before spending more (`paid-ads`, `cro`).

## Step 5 — GDPR and brand limits (non-negotiable)
- Legal basis: segmenting your own customers for your own marketing is legitimate interest; sending marketing emails needs the consent or soft opt-in already collected (similar products, unsubscribe link in each email). Respect unsubscribes before building any list.
- **Glykéa**: buying diabetes supplies reveals health data (GDPR Art. 9). Never upload Glykéa customer lists to Meta, TikTok or Google (no Custom Audiences, lookalikes or Customer Match, not even as exclusion lists, even hashed). Segment only inside the shop's own email tool, without labels mentioning a condition.
- **Novalyx**: no consumer ad audiences; segment for email only, B2B/lab tone, no usage or dosage content in any segment message.
- **Aqualyx**: hashed lists for ad exclusion are possible only if consent covered it and `rgpd-shop` checks pass; mention it in the privacy policy.
- No fake urgency or personalised price discrimination; an offer to a segment must be a real, time-limited, clearly stated offer.
- Keep segment files only as long as needed; retention per `rgpd-shop`.

## Step 6 — Review monthly
Track per month: number in each segment, % of customers with a 2nd order within 2 C, median margin per order, CLV per channel. Check that win-back messages actually bring orders; stop what does not.

## Common mistakes
| Problem | Fix |
|---|---|
| Thresholds copied from another business | Use the buying cycle C from your own data |
| One large B2B order makes a "best customer" | Separate B2B, use median values |
| CLV looks great but the shop loses money | CLV on margin after fees, shipping and discounts |
| Win-back sent to someone who just ordered | Refresh the export before each send |
| Glykéa list uploaded to an ad platform | Forbidden: health data |

## Output
Reply in French: the segments with their size (no emails shown), the cycle C used per brand, median margin and CLV per brand or channel, the CAC ceiling, and one action per segment with the skill to use for it.
