---
name: add-product
description: Use whenever a molecule or format is added to, re-priced on, or put back on the Novalyx shop (new kit, "à venir" product, price change, new lot in stock). Mandatory checklist so nothing goes live unchecked: same price in src/App.jsx and api/checkout.mjs, correct status, a clean "kit de 10 flacons" photo looked at full size and on a phone screenshot before pushing, and a check of the live page after deploy.
---

# Ajouter ou modifier un produit sur Novalyx

Written for the Novalyx repo (React/Vite + Vercel). Born from a real mistake (22 Dec 2026): glutathione was added with an old single-vial photo whose label was badly composited (flat text on a round vial, green fringes on "600", smudge, cut band) and which did not match the "KIT DE 10 FLACONS" caption. The page text and price were checked, the photo was not. **Rule: never push a product without having looked at its photo yourself, full size and on a phone screenshot.**

The owner works from his phone only and has no PC: he sees the site exactly as a customer does. Anything that looks wrong on a phone is a bug.

## 1. Data (always both files, same values)
- `src/App.jsx` → `WHOLESALE` (kit price, one format per molecule) and `api/checkout.mjs` → `PRICES`. Identical, or the customer pays a different price than displayed.
- Price rules the owner set: round tens; a kit price never goes back down once reached; +20 € when endotoxin testing is added to a molecule's lots; blends (GLOW, KLOW) priced separately.
- Status: a product is orderable only if its id is in `AVAILABLE` (and stock set in `api/stock.mjs` → `START_STOCK`, `START_DATE`, `UNITS`). Otherwise it shows "À venir" with its price. "Me prévenir" (`NOTIFY_FORMATS`) only where the owner asked.
- Product name in the visitor's language (French names map near the top of App.jsx). Never "retatrutide" anywhere customers or payment tools see it: always "GLP-3RT".
- Test the server price: `node -e "import('./api/checkout.mjs').then(m=>console.log(m.computeOrder([{id:'<id>',size:'<size>',qty:1}],'FR')))"`.

## 2. Photo (the step that was skipped)
The shop sells kits of 10, so every product card and sheet shows a **kit-of-10 photo** from `public/products/kit/<id>-<dose>.jpg`, and the id+dose must be added to `KIT_PHOTOS` in App.jsx. A single-vial photo under a "KIT DE 10 FLACONS" caption is wrong.

Making a kit photo when none exists:
- Start from an existing kit photo with a product name of similar length (same base photo, same lighting), e.g. `kit/tesamorelin-5-mg.jpg` for an 11-letter name.
- Erase only the product-specific text (name, dose line) with inpainting; find old-text pixels by diffing against 2-3 other kit photos.
- Rewrite the text with the label fonts: name in Source Serif 4 SemiBold (white), dose in Poppins Bold (pink), "LYOPHILIZED PEPTIDE" in Poppins Medium. Same height and left alignment as the original, never wider than the space before the QR code.
- Back row: the labels are seen partly through the front vials' glass. Draw the new text only where the label is visible (full strength on clean label, about half through glass, none on metal or stopper).

Look at the result before anything else. Every point must pass:
- [ ] Name spelled right, same font and size as the other kits, text straight and level
- [ ] Dose right (e.g. 600 mg), in pink, with no colour fringes or halos
- [ ] Nothing cut, no smudge, no leftover letters from the old name (front and back rows)
- [ ] Looks like the other kit photos side by side (put it next to `kit/ghk-50-mg.jpg`)
- [ ] "FOR RESEARCH USE ONLY" band intact

When a real photo from the owner exists, it replaces the composite (real product first).

## 3. Before pushing
- Build in a clean copy (`npm install && npm run build`; it prerenders `/produit/<id>`) and check the page renders.
- Take a Playwright screenshot of the product sheet emulating an iPhone and **look at it**: photo, caption, price, "À venir" / "En stock", name.
- Show the photo to the owner when it is new, and wait for his OK if he asked to validate.

## 4. After pushing
- Commit on main only what was asked, push, check the commit status on GitHub (Vercel: success).
- Screenshot the live page on a phone emulation and look at it again. Tell the owner what changed in one or two sentences.
