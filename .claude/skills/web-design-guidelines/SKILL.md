---
name: web-design-guidelines
description: "Use when reviewing UI code of the Novalyx, Aqualyx or Glykéa shops (React/Vite on Vercel) for accessibility, focus, forms, animation, typography, performance, i18n and copy: \"review my UI\", \"check accessibility\", \"audit design\". Findings in file:line format."
---

# Web interface guidelines (revue de code UI)

Adapted from vercel-labs/agent-skills `skills/web-design-guidelines` (MIT, © Vercel), with the rule list from vercel-labs/web-interface-guidelines `command.md` (commit 434b7f9, MIT, © Vercel) inlined so it works with no network; rewritten standalone for Novalyx/Aqualyx/Glykéa with French-locale and brand-copy additions.

Write the review in French unless the user asks otherwise; keep code tokens, file paths and the `file:line` format as is.

## How it works

1. Take the files or glob the user named. If none, ask which files to review (for the shop, the usual suspects are page components, product page, cart/checkout, forms, header/nav, modals).
2. Read each file fully.
3. Check every rule below. Do not fetch rules from the network: this list is the reference.
4. Output findings in the terse format at the end. No preamble.

Be concise but complete; sacrifice grammar for brevity. High signal-to-noise. Only report real problems you can point to on a line.

## Rules

### Accessibility
- Icon-only buttons need `aria-label`
- Form controls need `<label>` or `aria-label`
- Interactive elements need keyboard handlers (`onKeyDown`/`onKeyUp`)
- `<button>` for actions, `<a>`/`<Link>` for navigation (not `<div onClick>`)
- Images need `alt` (or `alt=""` if decorative)
- Decorative icons need `aria-hidden="true"`
- Async updates (toasts, validation) need `aria-live="polite"`
- Semantic HTML (`<button>`, `<a>`, `<label>`, `<table>`) before ARIA
- Headings hierarchical `<h1>`–`<h6>`; include a skip link to main content
- `scroll-margin-top` on heading anchors
- Meaningful media needs captions, transcripts or descriptions as applicable
- Media controls need keyboard support; decorative media hidden from assistive tech

### Focus states
- Interactive elements need visible focus: `focus-visible:ring-*` or equivalent
- Never `outline-none` / `outline: none` without a focus replacement
- `:focus-visible` over `:focus` (no ring on click)
- Group focus with `:focus-within` for compound controls
- Sticky headers/footers/overlays must not cover the focused element

### Forms
- Inputs need `autocomplete` and a meaningful `name`
- Correct `type` (`email`, `tel`, `url`, `number`) and `inputmode`
- Never block paste (`onPaste` + `preventDefault`)
- Labels clickable (`htmlFor` or wrapping the control)
- Spellcheck off on emails, codes, usernames (`spellCheck={false}`)
- Checkbox/radio: label and control share one hit target (no dead zones)
- Submit button stays enabled until the request starts; spinner during the request
- Errors inline next to fields; focus the first error on submit
- Placeholders end with `…` and show an example pattern
- `autocomplete="off"` on non-auth fields that would trigger password managers
- Warn before navigating away with unsaved changes (`beforeunload` or router guard)

### Animation
- Honor `prefers-reduced-motion` (reduced variant or disabled)
- Animate `transform`/`opacity` only (compositor-friendly)
- Never `transition: all`; list properties explicitly
- Correct `transform-origin`
- SVG: transforms on a `<g>` wrapper with `transform-box: fill-box; transform-origin: center`
- Animations interruptible; respond to input mid-animation
- Autoplay motion over 5 seconds next to other content needs pause/stop/hide controls
- Muted decorative loops stop under `prefers-reduced-motion`

### Typography
- `…` not `...`
- Curly quotes, not straight `"` (in French: « guillemets » with non-breaking spaces inside)
- Non-breaking spaces: `10&nbsp;MB`, `⌘&nbsp;K`, brand names, and in French before `;` `:` `!` `?` and between number and unit or currency (`19,90&nbsp;€`, `5&nbsp;mg`)
- Loading states end with `…`: "Chargement…", "Enregistrement…"
- `font-variant-numeric: tabular-nums` for number columns and price comparisons
- `text-wrap: balance` or `text-pretty` on headings (no widows)

### Content handling
- Text containers handle long content: `truncate`, `line-clamp-*` or `break-words` (long French product names and German/EN translations included)
- Flex children need `min-w-0` to allow truncation
- Handle empty states (empty cart, no search result, empty category); no broken UI on empty strings/arrays
- User-generated content: plan for short, average and very long inputs

### Images
- `<img>` needs explicit `width` and `height` (prevents CLS)
- Below-the-fold images: `loading="lazy"`
- Above-the-fold critical image (hero, main product photo): `fetchpriority="high"` (or framework `priority`)

### Performance
- Large lists (over 50 items, e.g. a full catalogue grid): virtualize or `content-visibility: auto`
- No layout reads in render (`getBoundingClientRect`, `offsetHeight`, `offsetWidth`, `scrollTop`)
- Batch DOM reads/writes; don't interleave
- Prefer uncontrolled inputs; controlled inputs must be cheap per keystroke
- `<link rel="preconnect">` for CDN/asset domains (image CDN, payment provider)
- Critical fonts: `<link rel="preload" as="font">` with `font-display: swap`
- `<video autoplay muted loop playsinline>` over animated GIF, with a still alternative
- Short non-essential loops: H.264 MP4 source for Safari, `prefers-reduced-motion` media condition, still fallback

### Navigation & state
- URL reflects state: filters, sort, tabs, pagination, open panels in query params
- Links use `<a>`/`<Link>` (Cmd/Ctrl+click, middle-click work)
- Deep-link all stateful UI (if it uses `useState`, consider URL sync)
- Destructive actions (remove from cart, delete address) need confirmation or an undo window, never immediate

### Touch & interaction
- `touch-action: manipulation` (no double-tap zoom delay)
- `-webkit-tap-highlight-color` set intentionally
- `overscroll-behavior: contain` in modals, drawers, sheets (cart drawer, mobile menu)
- Page rubber-band suppression: `overscroll-behavior: none` on `<html>` only inside `@media (pointer: fine)`; keep touch defaults for pull-to-refresh
- During drag: disable text selection, `inert` on dragged elements
- Drag/swipe/pinch gestures (image galleries, carousels) need tap/click and keyboard alternatives
- `autoFocus` sparingly: desktop only, single primary input; avoid on mobile

### Safe areas & layout
- Full-bleed layouts need `env(safe-area-inset-*)` for notches (sticky add-to-cart bars included)
- No unwanted scrollbars: `overflow-x-hidden` on containers, fix the overflowing content
- Flex/grid over JS measurement for layout

### Dark mode & theming
- `color-scheme: dark` on `<html>` for dark themes (scrollbars, inputs)
- `<meta name="theme-color">` matches the page background
- Native `<select>`: explicit `background-color` and `color` (Windows dark mode)

### Locale & i18n
- Dates/times: `Intl.DateTimeFormat`, not hardcoded formats (`'fr-FR'` → 14/12/2026)
- Numbers/currency: `Intl.NumberFormat` (`new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'EUR' })` → `19,90 €`), never `"€" + price.toFixed(2)`
- Detect language via `Accept-Language` / `navigator.languages`, not IP; never force-redirect, offer a switch
- `<html lang>` matches the page language (`fr` / `en`)
- Brand names, codes, identifiers: `translate="no"` (Novalyx, Aqualyx, Glykéa, product references, lot numbers)

### Hydration safety
- Inputs with `value` need `onChange` (or use `defaultValue`)
- Date/time rendering guarded against server/client (or prerender/client) mismatch
- `suppressHydrationWarning` only where truly needed

### Hover & interactive states
- Buttons/links need a `hover:` state
- Interactive states raise contrast: hover/active/focus more prominent than rest

### Content & copy
- Active voice: "Ajoutez au panier" / "Install the CLI", not passive
- Headings and buttons: Title Case in English UI (Chicago); **sentence case in French UI** ("Ajouter au panier", not "Ajouter Au Panier")
- Numerals for counts: "8 produits" not "huit produits"
- Specific button labels: "Valider la commande", "Save Address", not "Continuer"/"Continue"
- Error messages say how to fix, not just what failed
- Second person; avoid first person (French: pick tu or vous and keep it site-wide; vous by default for these brands)
- `&` over "and"/"et" only where space is tight

### Anti-patterns (always flag)
- `user-scalable=no` or `maximum-scale=1` disabling zoom
- `onPaste` with `preventDefault`
- `transition: all`
- `outline-none` without a focus-visible replacement
- Inline `onClick` navigation without `<a>`
- `<div>` or `<span>` with click handlers (should be `<button>`)
- Images without dimensions
- Large arrays `.map()` without virtualization
- Form inputs without labels
- Icon buttons without `aria-label`
- Hardcoded date/number/price formats (use `Intl.*`)
- `autoFocus` without clear justification
- Animated GIF where compressed video fits
- Gesture-only action without tap/click and keyboard alternative

## Shop and brand-copy checks (added for these stores)

Flag in the same format when you see them in UI strings:
- **Novalyx**: any wording implying human use, dosing, protocols, health/fitness/anti-aging benefit, before/after; product pages and cart missing a visible "Research Use Only / Usage recherche uniquement" mention.
- **Aqualyx**: medical or injection claims in copy.
- **Glykéa**: claims about blood sugar, dosing, health outcomes, or anything reading like medical advice.
- Fake urgency/scarcity (countdown that resets on reload, invented "3 personnes regardent ce produit", stock counters not tied to real stock), fake or unsourced ratings/reviews hardcoded in the UI.
- Checkout basics (French law): total price incl. VAT and delivery visible before payment, final button worded with an explicit payment obligation ("Commander avec obligation de paiement" or equivalent clear wording), links to CGV, mentions légales, confidentialité; pre-ticked marketing consent boxes are not allowed.
- Cookie/consent banner: "Refuser" as easy as "Accepter" (CNIL); trackers not loaded before consent.

Report these like any other finding; for legal points, say "à vérifier" rather than asserting a violation when context is missing.

## Output format

Group by file. Use `file:line` (clickable in editors). Terse findings. State issue + location; explain only when the fix is not obvious. No preamble, no closing summary beyond a one-line count if useful.

```text
## src/components/AddToCart.jsx

src/components/AddToCart.jsx:42 - bouton icône sans aria-label
src/components/AddToCart.jsx:18 - input quantité sans label
src/components/AddToCart.jsx:55 - animation sans prefers-reduced-motion
src/components/AddToCart.jsx:67 - transition: all → lister les propriétés

## src/components/CartDrawer.jsx

src/components/CartDrawer.jsx:12 - overscroll-behavior: contain manquant
src/components/CartDrawer.jsx:34 - "..." → "…"
src/components/CartDrawer.jsx:51 - prix formaté à la main → Intl.NumberFormat('fr-FR', EUR)

## src/pages/Product.jsx

src/pages/Product.jsx:88 - mention RUO absente près du bouton d'achat (Novalyx)

## src/components/Footer.jsx

✓ pass
```

If the user asks for fixes after the review, apply them file by file and keep behaviour unchanged otherwise.
