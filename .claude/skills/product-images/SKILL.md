---
name: product-images
description: Use when making or fixing product photos for Glykéa, Aqualyx or Novalyx (white-background packshots, lifestyle shots, infographics, ad and social visuals, Google Shopping / Meta catalog / marketplace image specs, web optimisation) with a phone, always showing the real product.
---

# Product images (packshots e-commerce)

Adapted from coreyhaines31/marketingskills `skills/image` (MIT licence, © Corey Haines), rewritten standalone as an e-commerce packshot guide for Novalyx Research, Aqualyx Lab Solutions and Glykéa. SaaS parts (UI mockups, directory banners, app stores), model price tables, shell commands and reference files removed; marketplace specs and a strict real-product rule added. Answer the user in French unless asked otherwise.

The user shoots with a phone. Everything here must work with a phone, daylight and cheap props.

---

## The rule above all others

**Always show the real product. Never let AI invent packaging, labels, logos, certifications, quantities or claims.**

- Packshots are photos of the actual item, with its actual label, readable and unaltered.
- AI or editing may: remove or replace the background, clean dust, straighten, fix exposure, extend the canvas, place a real product photo into a simple scene. It may not: redraw the label, add a CE mark, a "certifié", a lot number, a dosage, a quantity, a texture or an accessory that is not in the box.
- If a generated scene is used around the real product, check every pixel of the product against the original photo. Any change to the product → reject.
- AI-generated people or bodies in marketing must be labelled "Image virtuelle" where French influencer/advertising rules apply, and never pass as real customers. Retouched bodies or faces in that context: "Image retouchée".
- Misleading images are a misleading commercial practice under French consumer law, and marketplaces suspend listings for them.

---

## 1. Context to gather

Ask once, only what is missing: brand and product (exact name, size, quantity, what is in the box); where the image will go (own site, Google Shopping, Meta/TikTok catalog, ads, marketplace); current photos available; brand colours and fonts; phone model.

---

## 2. The image set per product

| # | Image | Purpose |
|---|---|---|
| 1 | **Main packshot, white background** | Search results, Shopping, catalogs. Product alone, front, label readable |
| 2 | Back / label detail | Composition, specs, lot, legal mentions as printed |
| 3 | Contents / what's in the box | Everything included, nothing more, counted |
| 4 | Scale | Product in a hand or next to a common object |
| 5 | Infographic | 3–4 true facts: size, quantity, material, compatibility |
| 6 | Lifestyle / in context | The product used as a supply in a real setting |
| 7 | Packaging and delivery | What arrives at the door |

Brand-specific context shots:
- **Glykéa**: kit packed in a bag or school pencil case, cooling pouch in a beach bag, a patch on an arm over a sensor (adult model with written consent, or the founder), supplies organised in a drawer. No glucose values on any screen, no injection in progress, no children's faces.
- **Aqualyx**: vials on a clean lab bench, next to lab glassware, in a box ready to ship, document folder beside it. Gloved hands at most. No syringe drawing liquid, no body, no medical setting implying patient use.
- **Novalyx**: white background, lab context only (vial rack, labels, cold-chain packaging). No bodies, gym, syringes in use, before/after, mirrors, "transformation" scenes. Visible "Research Use Only" mention when it is on the real label.

---

## 3. Shooting white-background packshots with a phone

Set-up (under €40):
- A white foam board or a white paper sweep (curved, no visible horizon), two white cards as reflectors, a small phone tripod.
- Light: big window with indirect daylight, or a cheap light tent with two LED panels. No direct sun, no flash.
- Phone: main lens or 2× (not ultra-wide: it distorts), focus and exposure locked on the label, grid on, highest resolution, HDR off if it creates halos.

Shot list per product: front, 3/4, back, top if relevant, contents laid flat, in hand for scale. Clean the product first (dust and fingerprints show).

Editing on the phone:
1. Crop square, product centred.
2. Remove background to pure white (#FFFFFF); check edges and that transparent vials keep their real look.
3. Correct white balance so white is neutral, not blue or yellow.
4. Keep a soft natural shadow or none; same choice for the whole catalogue.
5. Export the master at high resolution, then sized copies per destination.

Consistency across the catalogue: same angle, same margins, same shadow style, same lighting temperature.

---

## 4. Specs by destination (verify on the platform before upload; rules change)

| Destination | Main image rules |
|---|---|
| **Own site (Vercel/React)** | Square master 2000×2000; served as WebP/AVIF in the sizes actually displayed |
| **Google Merchant Center / Shopping** | At least 100×100 (250×250 for apparel), 800×800+ recommended; up to 64 MP and 16 MB; no promotional text, watermarks, logos added over the product or borders; product clearly visible, real product only; image must match the landing page |
| **Meta / Instagram catalog** | At least 500×500, square 1080×1080 recommended; no misleading overlays |
| **TikTok catalog / Shop** | Square, high resolution, white or clean background for the main image; check the Seller Center guide for current minimums |
| **Amazon (if ever used)** | Main image: pure white background (RGB 255,255,255), product fills about 85% of the frame, 1000 px+ on the longest side for zoom, no text, badges or watermarks. Health and research products are often restricted categories: check before listing |
| **Other marketplaces (Cdiscount, ManoMano...)** | Usually white background, square, no text on the main image; read their seller guide |

Ads and social sizes: feed 1080×1080 or 1080×1350 (4:5); Reels/Stories/TikTok 1080×1920 (9:16) with text and product inside the central safe area.

---

## 5. Infographics

- 3–4 facts maximum, each true and from the product sheet: dimensions, quantity per pack, material, what it fits, storage temperature range if stated by the manufacturer.
- Large text readable on a phone; brand fonts and colours; real product photo in the middle.
- Allowed for Glykéa: "Lot de 30", "Compatible capteurs [modèle] (si vérifié)", "Adhésif hypoallergénique (si indiqué par le fabricant)".
- Not allowed: health benefits, glucose claims, "recommandé par les médecins", invented certifications, stars or review counts that are not real.
- Never put infographic text on the main Shopping/marketplace image.

For more designed visuals (posters, banners), see canvas-design; for layout quality, no-ai-look.

---

## 6. Using AI image tools safely

Good uses:
- Background removal and clean white backgrounds.
- A simple scene (bench, table, bag) generated around a real, unaltered product cut-out.
- Extending a photo to another aspect ratio when the product stays untouched.
- Mood boards to plan a shoot (never published as the product).

Bad uses:
- Generating the product from text or "improving" its label.
- Generating hands applying a patch, people, children or medical scenes that look like real customers.
- Adding text inside the image with AI (it misspells): add text afterwards in a layout tool.

Prompt shape for scenes: subject (the real product photo, unchanged) + setting + lighting + composition + aspect ratio. Then compare the product area with the original.

---

## 7. Web optimisation

- Formats: WebP (default) or AVIF, JPEG fallback; PNG only for transparency; SVG for logos and icons.
- Resize to the displayed size (and 2× for sharp screens); don't send a 4000 px image to an 800 px slot.
- Compress: quality around 75–85% for photos; product pages should stay light (target well under 200 KB per image).
- Lazy-load images below the fold; never lazy-load the main product image (it is usually the page's largest element).
- Always set width and height to avoid layout shift.
- File names and alt text in French, descriptive: `glykea-patch-capteur-cgm-lot-30.webp`, alt "Lot de 30 patchs transparents pour capteur CGM Glykéa".
- Social preview image (Open Graph) 1200×630 per product or category page.

See seo-audit for image SEO and web-design-guidelines for front-end checks.

---

## 8. Checklist before publishing

- [ ] Real product, real label, readable, unaltered
- [ ] Nothing in the image that is not in the box
- [ ] No claim, certification, review count or badge that is not true and documented
- [ ] Main image: white background, no text, product fills the frame
- [ ] Same style as the rest of the catalogue
- [ ] Destination specs met (size, ratio, weight)
- [ ] People shown: written consent (droit à l'image); no children's faces; AI people labelled
- [ ] Brand guardrails respected (below)
- [ ] Optimised file, French file name and alt text

## Guardrails

- **Novalyx (RUO)**: no human-use, dosing, protocol, health, fitness, anti-aging or before/after imagery; lab context only.
- **Aqualyx**: lab/professional context only; no medical or injection imagery.
- **Glykéa**: supplies, not treatment; no glucose values, dosing or health-outcome imagery; no medical advice in captions.
- No fake reviews, fake stars, fake "best seller" or scarcity badges.
- No commands, uploads or account actions on the user's behalf without explicit approval.

## Related skills

ad-creative, social, paid-ads (Shopping feeds), canvas-design, no-ai-look, seo-audit, schema-markup, cro, video-making.
