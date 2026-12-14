---
name: canvas-design
description: "Use when making a static visual (poster, banner, social visual, flyer, packaging mood board, art piece) as PNG or PDF for Novalyx, Aqualyx or Glykéa: design philosophy first, then a crafted canvas built locally with Python or HTML, real products only."
---

# Canvas design (visuels statiques PNG/PDF)

Adapted from anthropics/skills `skills/canvas-design` (Apache License 2.0, © 2026 Anthropic, PBC), modified and rewritten standalone for Novalyx/Aqualyx/Glykéa. Changes from the original: local rendering only (no font downloads, no font folder), brand guardrails, real-product rule, French replies.

Answer the user in French unless he asks otherwise. Text that appears on the visual is in the language of its audience (French by default).

## What this skill produces

Two files, always together:
1. A **design philosophy** (`.md`): a short aesthetic manifesto that the canvas then expresses.
2. The **canvas** itself: one `.png` or `.pdf` (more pages only if asked), about 90% visual, 10% essential text.

Use it for posters, social visuals, banners, flyers, catalogue covers, mood boards and abstract brand art. For product photo work (packshots, retouching, lifestyle scenes) use the product-images skill; for ad variations use ad-creative; for web pages use apple-design or ui-ux-pro-max.

## Step 1 — Write the design philosophy

Create a visual philosophy, not a layout or a template. The user's request is a foundation, not a cage.

**Name the movement** in one or two words ("Clinical Silence", "Cold Chain", "Measured Light").

**Write 4–6 concise paragraphs** on how the movement shows itself through:
- space and form
- color and material
- scale and rhythm
- composition and balance
- visual hierarchy

Rules for the philosophy:
- Each aspect once. No repeating color theory or spacing points unless adding depth.
- Stress craftsmanship more than once: the final work must look meticulously crafted, the product of deep expertise and countless hours, master-level execution, painstaking attention.
- Be specific about the direction but leave the canvas step room to interpret.
- Information lives in the design, not in paragraphs. Text on the canvas is rare and essential.
- Keep it generic: describe the aesthetic, not the campaign, so it could be reused.

Condensed examples of the register (the real one is 4–6 full paragraphs):
- **Concrete Poetry**: monumental color blocks, sculptural type (one huge word, tiny labels), Brutalist divisions; text as a rare, powerful gesture.
- **Chromatic Language**: color zones carry meaning, Albers-like interaction, small sans-serif labels only to anchor what color already shows.
- **Analog Meditation**: grain, vast negative space, whispered type, photobook pacing.
- **Geometric Silence**: strict grid, stark graphics, dramatic emptiness, Swiss precision.

Brand-fitting starting points (adapt, don't copy):
- Novalyx: laboratory order, precision, cool neutrals, measurement marks, restraint. Science as aesthetic, never as promise.
- Aqualyx: clarity, water, transparency, clean geometry, technical calm.
- Glykéa: warmth, everyday care, softness, reassurance through order, not medical drama.

## Step 2 — Find the subtle reference

Before drawing, identify the conceptual thread in the request and weave it into form, color and composition quietly. Someone who knows the subject feels it; anyone else sees a masterful composition. Like a jazz quote: present, never announced.

## Step 3 — Build the canvas (locally, no downloads)

Make one highly visual, design-forward page. Treat the philosophy like a scientific bible: systematic marks, repeated elements, layered patterns that reward a long look, sparse clinical typography, discreet reference markers as if from an imaginary discipline, a limited and cohesive palette.

**How to render** (use only what is already installed; never install packages or download fonts):
- Python: Pillow for raster PNG, matplotlib for precise geometry and vector PDF, reportlab for print PDF. Work at final pixel size (for example 1080×1350 Instagram, 1080×1920 TikTok/Stories, A4 or A3 at 300 dpi for print).
- HTML/CSS/SVG: write a self-contained page and render it to PNG/PDF with a locally installed headless browser if one exists. In HTML, fonts may come from Google Fonts via a `<link>` (the only external resource allowed) or from system fonts.
- If no renderer is available for the chosen route, switch route rather than installing anything.

**Fonts**: use system fonts already on the machine (list them first, e.g. via matplotlib's font manager or `fc-list`; typical families: DejaVu, Liberation, Noto) or Google Fonts loaded in HTML. Pick deliberately: usually a thin or light weight for labels, one expressive family at most for a display gesture. Mixing two families is plenty.

**Text on the canvas**:
- Minimal and visual-first; context decides whether it whispers or shouts.
- Nothing falls off the page, nothing overlaps, every element has margins and breathing room. Check this explicitly before delivering. This is non-negotiable.
- French typography when in French: « guillemets », non-breaking space before ; : ! ? and inside guillemets, accents on capitals (É, À).

**Craft standard**: it must look like it took countless hours by someone at the top of the field. Never cartoony or amateur, even for a promo. No generic AI look (see no-ai-look): no random gradients, no glossy 3D blobs, no stock-style glow.

## Step 4 — Refine, don't add

Assume the first version is not yet pristine. Take a second pass on the code:
- Do not add new shapes or effects. Ask: how can what is already here become more cohesive?
- Tighten alignment to the grid, rebalance spacing, reduce the palette, check every text box and edge.
- Re-render, look at the output image, fix anything clipped, crowded or misaligned.

## Multi-page option

When more pages are asked, treat page one as the first page of a coffee-table book: same philosophy, each page a distinct variation, together telling a quiet story. Bundle in one PDF or several PNGs.

## Real product only (packaging and product depictions)

When a visual shows a product, a vial, a box, a label or packaging:
- Show only **real products that exist in the catalogue**, using real product photos supplied by the user or present in the project. Never invent a product, a reference, a strength, a size or a variant.
- **Never invent label text**: no made-up concentrations, lot numbers, purity percentages, expiry dates, certifications (CE, ISO, GMP, "pharma grade", "made in France"), awards, logos or seals. If the real label is not available, keep the product abstract (silhouette, blurred, label turned away) or leave it out.
- Don't redraw or alter a real label so it says something it doesn't.
- Mock-ups for a future packaging must be clearly labelled as draft/maquette in the file name and to the user, and still contain no unverified claims.
- No other brand's logo, trademark or recognisable packaging; no copying an existing artist's work.

## Guardrails (all brands)

- **Novalyx Research** (research peptides, Research Use Only): never depict or suggest human use: no syringes in a body context, no people injecting, no bodies, muscles, slimming silhouettes, faces "rejuvenated", before/after, fitness or anti-aging imagery, no dosing, no protocols. If any product text appears, "For research use only / Usage recherche uniquement" must be legible. Laboratory context only (bench, glassware, analytical aesthetics).
- **Aqualyx Lab Solutions** (bacteriostatic and lab waters, for labs and professionals): no medical or injection claims or scenes; lab and professional context only.
- **Glykéa** (diabetes daily-care supplies): supplies, not treatment. No claims or imagery about blood-sugar control, dosing, curing or health outcomes; no glucose readings or numbers on screens; no medical advice. Everyday, dignified, real-life care.
- No fake urgency or scarcity ("-70% ce soir seulement" when false), no invented statistics, no fake testimonials or star ratings on visuals.
- Some ad platforms forbid Novalyx products altogether (and restrict medical supplies): say so honestly if the visual is meant for ads, rather than designing around the rules.

## Common formats

| Use | Size | Notes |
|---|---|---|
| Instagram feed | 1080×1350 px PNG | Keep key text inside the central 1080×1080 |
| TikTok / Stories cover | 1080×1920 px PNG | Leave ~250 px free top and bottom for app UI |
| Site hero / banner | 2400×1200 px PNG (export also at half size) | Text can live in HTML instead, for accessibility and SEO |
| Flyer / poster print | A5, A4 or A3 PDF at 300 dpi | 3 mm bleed if going to a printer; CMYK conversion is the printer's step |
| Catalogue cover | A4 PDF | Same philosophy as the inner pages |

## Pre-delivery checklist

- [ ] Philosophy `.md` written, 4–6 paragraphs, named movement
- [ ] Nothing clipped, nothing overlapping, margins respected (checked on the rendered image, not just in code)
- [ ] Palette limited and coherent; type families deliberate (two at most)
- [ ] French typography correct if French text
- [ ] Only real products and real label text; no invented claims, certifications or numbers
- [ ] Brand guardrails respected (RUO, no medical/health claims)
- [ ] Exact pixel size or page size as requested

## Delivery

Send both files (philosophy `.md` + canvas `.png`/`.pdf`) and, in French, a two-line note: the movement name and the format/size. Mention any guardrail that shaped the choices (for example "étiquette laissée floue faute de visuel réel").
