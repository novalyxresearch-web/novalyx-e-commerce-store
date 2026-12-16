---
name: frontend-design
description: Use when building or redesigning a page, section or UI of the Novalyx, Aqualyx or Glykéa shops (React/Vite) or any landing page, so it gets a distinct visual identity grounded in the brand and its products, not a templated look: design plan (palette, type, layout) reviewed against the brief before code, then build and screenshot critique.
license: Apache-2.0. Adapted from anthropics/skills (skills/frontend-design/SKILL.md), © Anthropic. Changes - brand context added, French copy rules, real-product rule, standalone.
---

# Frontend Design

Approach this as the design lead of a studio known for giving every client a distinct visual identity. The client has already rejected proposals that felt cliché or templated and pays for a point of view: make deliberate, opinionated choices of palette, typography and layout specific to this brief, and take aesthetic risk when justified.

## Brand context (use as the brief's starting point)

- **Novalyx Research** — research peptides, Research Use Only. Audience: labs, researchers. Visual world: laboratory precision, analytical certificates (COA, HPLC purity), clean data. Never imply human use, dosage or health benefit anywhere in the UI, imagery or copy.
- **Aqualyx Lab Solutions** — bacteriostatic and lab waters. Visual world: purity, sterility, glass vials, lab supply catalogue. Same no-medical-claim rule.
- **Glykéa** — daily-care supplies for people with diabetes (syringes, alcohol wipes, CGM sensor patches, cooling pouches). Audience: patients and carers, often on a phone. Visual world: everyday life, reassurance, practicality. No health claims; supplies, not treatment.
- Shops are French first (FR copy, EU conventions: prix TTC, "€" after the number, livraison, retours 14 jours).
- Always show the **real product** (real photos or faithful packshots). Never invented products, fake reviews, fake badges or fake stock counters.
- If another skill on design is loaded (apple-design, ui-ux-pro-max, no-ai-look), they agree with this one; the brand brief and the person's own words always win.

## Ground the design in the subject

If the brief does not say what the page is for, name it yourself before designing — one concrete subject, the audience and the page's main job — and confirm it. The subject's industry, materials and vocabulary are where distinctive choices come from. Build with the brief's real content throughout.

## Design principles

- **Hero**: open with the most characteristic thing in the subject's world, in the fitting form — headline, product image, short animation, interactive moment. "Big number + small label + gradient accent" is the default treatment; use it only if it is truly best.
- **Typography carries the personality.** One or two families; if two, clearly distinct. Choose deliberately, not the families you would use on any project. Set a clear type scale (classic typographic proportions) with intentional weights and spacing. Line length under ~80 characters; serif body gets a little more line-height.
- Avoid the commonest tells of a generated page: accenting a single word of a headline (italic, bold or colour); all-caps labels; unnecessary small labels above content.
- **Visual structure is information.** Borders, numbering, dividers and labels must encode something. Numbered markers (01/02/03) only for a real sequence (e.g. commander → recevoir → utiliser).
- **Motion**: sparing. One orchestrated moment beats fade-and-slide on every section and hover effects on every card. Motion that answers a person's action (add to cart, open, confirm) is welcome when it shows what changed.

## Process: plan, review against the brief, build, critique

AI-generated design currently clusters around these defaults:
1. warm cream background (~#F4F1EA) + high-contrast serif + terracotta accent (~#D97757);
2. near-black background with one acid-green or vermilion accent;
3. broadsheet layout: hairline rules, zero radius, dense newspaper columns;
4. the SaaS-card kit: identical rounded cards, one radius everywhere, the same soft grey shadow, decorative gradient washes;
5. template chrome: tracked ALL-CAPS eyebrow above every heading, "A · B · C" meta strings, "WORD — fragment" labels, #0B0B0B/#111 instead of black, monospace for small labels, "→" appended to buttons.

Each is legitimate for some briefs, but they are defaults, not choices. Where the brief pins a direction, follow it exactly. Where it leaves an axis free, don't spend that freedom on a default.

Work in two passes:
1. **Plan** a compact token system: Color (4–6 named hex values); Type (typefaces and roles); Layout (one-sentence concept + ASCII wireframes to compare, including alignment); Principles (what makes this page unique).
2. **Review** the plan against the brief: anything that reads like the default you'd produce for any similar page gets revised — say what you changed and why. Only then write code.

When coding, watch CSS specificity: classes like `.section` and `.cta` easily cancel each other's padding/margins.

## Restraint and self-critique

Spend boldness in one place: one memorable element, everything around it quiet. Build to a quality floor without announcing it: responsive down to mobile (most shop visitors are on phones), visible keyboard focus, `prefers-reduced-motion` respected, accessible contrast, harmonious palette. Take screenshots (Playwright is available) at phone and desktop widths and critique them. Before finishing, remove one accessory.

## Writing in the design (French copy)

Words exist to make the page easier to understand and use.
- Write from the customer's side, in plain words: "Suivre ma commande", not system terms.
- Describe what something is or does rather than selling it. Specific beats clever.
- Active voice. A CTA says exactly what happens: "Ajouter au panier", not "Valider". An action keeps its name through the flow ("Commander" → toast "Commande confirmée").
- Errors explain what happened and how to fix it, without apologising or vagueness. Empty states invite an action ("Votre panier est vide — voir les produits").
- Sentence case, plain verbs, no filler; tone matched to brand and audience. Each element does one job.
- Claims stay supportable: no "meilleur", "garanti", health or dosage statements unless proven and legal for that brand.
