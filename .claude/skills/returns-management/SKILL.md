---
name: returns-management
description: Use when a Novalyx, Aqualyx or Glykéa customer wants to return, cancel or get refunded, a parcel arrives damaged or wrong, or when writing or checking the returns policy, CGV, FAQ or chatbot answers on returns: French 14-day withdrawal right and its exceptions, 2-year legal conformity guarantee, refund deadlines, quarantine of returned goods, no resale of unsealed vials or opened sterile items.
---

# Returns, withdrawal & refunds

Adapted from `returns-management` in finsilabs/awesome-ecommerce-skills (MIT licence). Rewritten for a small French shop (custom React/Vite site, Stripe Checkout, BTCPay, bank transfer, Colissimo) instead of Shopify/WooCommerce apps and US carriers; French consumer law and product-safety rules added. Works standalone. Not legal advice: for a dispute with real money at stake, suggest checking with a lawyer or the shop's consumer mediator.

## Step 1 — Which rule applies?
| Situation | Rule (Code de la consommation) | What the customer gets |
|---|---|---|
| Changed their mind, product **still sealed** | **Droit de rétractation 14 jours** from receipt (L221-18), no reason needed | Refund of the products **and** the standard outbound shipping, within **14 days** of the withdrawal notice (L221-24); the shop may wait until the goods are back or proof of sending is received. Return cost is paid by the customer if the CGV say so |
| Changed their mind, vial or sterile item **unsealed** after delivery | Exception L221-28 5° (goods unsealed after delivery that cannot be returned for hygiene or health-protection reasons) | No withdrawal right — only if the CGV and the product page state this exception clearly before the order |
| Item damaged, wrong item, missing, not matching the COA or description | **Garantie légale de conformité** (L217-3 and following): **2 years** from delivery; defects showing in the first 24 months are presumed to exist at delivery (L217-7) | Repair or replacement, otherwise refund; the shop pays the return costs |
| B2B buyer (lab, pharmacy, university) | Consumer withdrawal right does not apply | Follow the contract / devis terms |

Brand notes:
- **Novalyx** (RUO peptides): sealed vials may be withdrawn within 14 days; unsealed vials are excluded (L221-28 5°). Never ask how the product was used and never discuss use in replies.
- **Aqualyx** (bacteriostatic/lab waters) and **Glykéa** (syringes, wipes, CGM patches): sealed sterile packs can be withdrawn; opened sterile packs fall under the hygiene exception if the CGV say so. A Glykéa return reason may reveal health data: ask only for what is needed (order number, product, photo of the problem), never for a diagnosis.

## Step 2 — Check the shop's own texts are consistent (do this first)
Read `src/App.jsx` and compare the CGV, FAQ and chatbot answers. In the current Novalyx code:
- CGV section "6. Droit de rétractation et retours" (shown when `CONFIG.BTC_ON` is true) correctly states **14 days** from receipt and the L221-28 5° exception.
- But the **FAQ** answer "Quelle est votre politique de retour ?" / "What is your returns policy?", the **chatbot** reply about returns, and the **other CGV branch** "6. Retours" (shown when `CONFIG.BTC_ON` is false) say "contactez-nous sous 7 jours" and do not mention the 14-day withdrawal right.
- A 7-day limit is fine only as a *request* to report transport damage quickly; it can never shorten the 14-day withdrawal right or the 2-year conformity guarantee. Flag this mismatch to the user and propose one consistent text (FR + EN, and DE/NL via the translation dictionary) for FAQ, chatbot and both CGV branches.
Also check that the product pages and checkout mention the unsealed-vial exception before purchase, and that the mediator (médiateur de la consommation) is named in the CGV.

## Step 3 — Handle a request (manual workflow, no app needed)
1. **Log it**: order number, date of delivery (Colissimo tracking), product, reason, photos if damage. Reply within 48 h.
2. **Decide** with the Step 1 table. If withdrawal: confirm receipt of the notice, give the return address, say who pays the return. If conformity: offer replacement first (if stock) or refund; send a prepaid Colissimo return label or reimburse the return cost.
3. **Receive and inspect**: put the parcel in a **quarantine** box, labelled with the order number. Check seals, lot number and expiry against the order.
4. **Restock or destroy**:
   - Sealed, intact, unexpired, lot traceable, cold chain not relevant or respected → may go back to stock (and update `STOCK_LEFT` / the start stock in `api/stock.mjs` if it counts sales automatically).
   - Any vial, sterile item or wipe with broken seal, damaged pack, unknown storage, or near expiry → **never resell**; record and destroy as lab waste.
5. **Refund** on the original payment method (L221-24), within 14 days of the withdrawal notice:
   - Stripe: refund from the Stripe dashboard (or `refunds` API) on the original PaymentIntent.
   - BTCPay: refund in BTC to an address the customer gives in writing, at the EUR amount paid (state the rate date); keep the exchange.
   - Bank transfer: refund by transfer to the account that paid.
   A voucher or store credit only if the customer explicitly accepts it.
6. **Close**: email the customer at each step (request received, parcel received, refund sent). Note the reason in a monthly list; repeated reasons on one product = fix the product, the photos or the description.

## Step 4 — Fraud and abuse
- Refund after the goods are back or proof of sending (allowed by L221-24), except for clear transport damage with photos where a replacement is cheaper.
- Same customer with repeated "missing parcel" claims → ask Colissimo for proof of delivery (signature / GPS) and see `fraud-chargebacks`.
- Never refuse a legal right because of a shop policy; a shorter "policy" is void against the Code de la consommation.

## Output
Reply in French. Say which rule applies and why, what to answer the customer (ready-to-send email in French, short and polite), what to do with the returned goods, how and by when to refund, and any inconsistency found in the shop's CGV/FAQ/chatbot with the corrected text.
