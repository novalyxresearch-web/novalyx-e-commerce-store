---
name: demand-forecasting
description: Use when deciding how much to reorder and when for Novalyx, Aqualyx or Glykéa (peptide vials, waters, syringes, wipes, patches): reorder points with long overseas lead times and supplier MOQs, safety stock, pre-orders, lots and expiry dates (FEFO), seasonal or campaign peaks, avoiding stockouts and dead stock with little cash.
---

# Demand forecasting & reorders

Adapted from `demand-forecasting` in finsilabs/awesome-ecommerce-skills (MIT licence). Rewritten for a small custom shop (React/Vite + `/api` on Vercel, stock counted in code, no Shopify/WooCommerce): paid planning apps removed, overseas supplier lead times, MOQs, lot numbers and expiry (FEFO) added. Works standalone with a spreadsheet or a CSV export.

## Goal
Know, per product, **when** to place the next supplier order and **how much**, so that real buyers are not turned away and cash is not stuck in stock that expires.

## Step 1 — Get the real numbers
1. **Current stock** per product/format. In the Novalyx shop: `STOCK_LEFT` (fallback) and the live figure from `/api/stock` (start stock − paid card and Bitcoin sales), `STOCK_SIZES`, `KIT_UNITS`, `KIT_SIZE` (the site sells kits of 10 vials in wholesale mode `WS`), `PREORDER_OPEN`, `NEXT_LOT` in `src/App.jsx` and `api/stock.mjs`.
2. **Sales history**: paid orders only (Stripe, BTCPay settled, bank transfers received). Exclude cancelled, refunded and test orders (the founder's test account). Ask for a CSV export if the data is not in the repo.
3. **Flag abnormal periods**: promo codes (`PROMOS`), TikTok spikes, a creator post, a B2B bulk order. Keep them out of the "normal" daily rate, but note how big they were.
4. **Supplier data per product**: lead time door-to-door (production + test at the lab + shipping + customs, often 3–6 weeks from Asia), MOQ (minimum order), price breaks, and how reliable the supplier was last time (late? short shipment?).
5. **Shelf life**: expiry date per lot (lyophilised vials, waters, sterile wipes and syringes all have one).

With less than ~3 months of sales, say clearly that the forecast is a guess and lean on pre-orders.

## Step 2 — Compute the reorder point
- Average daily demand = units sold over last 30 (or 60) normal days ÷ days.
- Lead time (days) = realistic door-to-door, use the worst recent case, not the supplier's promise.
- Safety stock = (peak daily demand − average daily demand) × lead time. For very low volumes, use simpler "X weeks of cover" (e.g. 2–3 weeks).
- **Reorder point = average daily demand × lead time + safety stock.**
- Days of cover = stock on hand ÷ average daily demand. **Critical** if cover < lead time, **warning** if cover < 2 × lead time.
- Subtract what is already ordered and on its way before ordering again (the classic double order).

Example: 0.5 kit/day, lead time 35 days, peak 1 kit/day → safety = 0.5 × 35 ≈ 18, reorder point ≈ 18 + 18 = 36 kits.

## Step 3 — Choose the quantity (MOQ, cash, expiry)
- Quantity = expected demand until the following order arrives + safety stock − stock on hand − stock on order, then round **up** to the supplier MOQ or carton.
- Check the cash: total purchase + lab tests (e.g. Janoshik per lot for Novalyx) + shipping + customs + TVA import. Use `profit-margin-analysis` for landed cost.
- **Expiry cap**: never buy more than you can sell well before the expiry date (keep a margin of at least 3–6 months of shelf life when sold). If the MOQ is bigger than what you can sell in time, negotiate a smaller first order, a split shipment, or use pre-orders.
- Slow products: prefer pre-order (`PREORDER_OPEN`, `NEXT_LOT`, `MIN_QTY`) over buying stock.

## Step 4 — Lots and FEFO
- Each delivery = one lot with its number, reception date, expiry date and (Novalyx) its own COA. Keep a simple lot table: lot, product, quantity received, expiry, COA link.
- Ship **FEFO** (first expired, first out), not just oldest first.
- A lot is sellable only once its COA is published (Novalyx) and quality is checked; quarantined or failed lots do not count as stock.
- Alert at 6 months and 3 months before expiry; plan a clearance (honest bundle or B2B offer, see `bundles-cross-sell`) rather than letting it expire. Never relabel or extend an expiry date.

## Step 5 — Peaks and campaigns
- Build a small calendar: planned promos, launches, creator posts, Black Friday, back-to-school / end of year for labs, summer for Glykéa cooling pouches.
- For each peak, multiply the daily rate by the lift seen last time (or a cautious guess) and order early enough: order date = peak date − lead time − safety margin.
- Glykéa: steady, recurring consumption → forecast from active customers × consumption per month (e.g. syringes per day), and link with `repeat-purchase` reminders.

## Step 6 — Keep it running
- Weekly (5 minutes): update stock, list critical/warning products, check open supplier orders.
- Monthly: compare forecast vs actual; if off by more than ~25 % twice, find why (new channel, lost customer, supplier late).
- Track supplier reliability: actual lead time and % of quantity delivered. If a supplier usually ships 80 %, order more or find a second source (`supplier-sourcing`).
- Keep `/api/stock` start values and the front-end fallback in sync after each delivery; only commit/push when the user asks.

## Don'ts
- No fake "low stock" messages to push sales: the low-stock label must show the real number.
- Don't let a one-off spike (one big B2B order, one viral post) set the normal rate.
- Don't buy paid planning software at this size; a sheet or a small script is enough.

## Output
Reply in French. Give a short table per product: stock, daily rate, days of cover, lead time, reorder point, status (critical / warning / ok), quantity to order rounded to MOQ, cash needed, expiry risk. Then the 1–3 orders to place now and the date of the next check.
