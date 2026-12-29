---
name: react-performance
description: Use when the Novalyx, Aqualyx or Glykéa shop (React 18 + Vite, /api functions on Vercel) feels slow on a phone, PageSpeed/Core Web Vitals scores drop, the JS bundle grows, a page or the cart lags when typing or scrolling, or before adding a heavy library, animation, dictionary or data file to src/App.jsx. Prioritised React performance rules (bundle size, waterfalls, re-renders, rendering) adapted to a Vite SPA with prerender — no Next.js features.
---

<!--
Source: vercel-labs/agent-skills, skill "react-best-practices" (Vercel Engineering), MIT licence.
https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices
Adapted for the founder's custom React/Vite shop on Vercel: Next.js / React Server Components rules removed,
rules inlined (no reference files needed), shop-specific checks and brand limits added.
-->

# React performance for the shops (Vite + Vercel)

A slow shop on mobile loses sales and ranking. Most buyers come from TikTok/Instagram on a phone, often on 4G. Rules below are ordered by impact: fix the top ones first, measure before and after, never refactor "for performance" without a measured problem.

## 0. Ground rules

- **Measure first.** Run `npm run build` and read the size table Vite prints (`dist/assets/*.js`, gzip column). Then test the live page on PageSpeed Insights (pagespeed.web.dev, mobile tab) — the founder can do this from his phone. Note LCP, INP, CLS and total JS before changing anything.
- **One change per commit**, re-measure, keep it only if it helps.
- **Never change prices, stock, promo logic or legal texts** while doing performance work. If a refactor touches `PRICES`, `WHOLESALE`, `PROMOS`, `ZONE_RATE`, `AVAILABLE`, `STOCK_SIZES` or anything in `api/*.mjs` pricing, stop and run the add-product / promo-codes checks (front and API must stay identical).
- **Behaviour must stay identical**: same texts in all languages (FR/EN/DE/NL), same RUO wording on Novalyx, no health claims on Glykéa, cookie consent still gating trackers.
- After any change, run the webapp-testing flow (home → product → cart → checkout, phone viewport) before pushing.

## 1. Bundle size (CRITICAL)

Everything imported at the top of `src/App.jsx` is downloaded and parsed before the first click.

1. **Load heavy modules only when needed** — `import()` inside an effect or event, not a top-level `import`. The shop already does this for the Vanta/three.js hero background (`Promise.all([import("three"), import("vanta/...")])`): keep that pattern, and skip the load entirely under `prefers-reduced-motion` or on low-end devices.
   ```jsx
   useEffect(() => {
     if (!enabled || data) return;
     import("./big-data.json").then(m => setData(m.default)).catch(() => {});
   }, [enabled, data]);
   ```
2. **Candidates to split in this shop** (check size first with `npm run build`):
   - Large JSON imported statically (e.g. `import VEILLE from "./veille.json"`) when only one page uses it → load it when that page opens.
   - Translation dictionaries for DE/NL living inside App.jsx → move to `src/i18n/de.json` / `nl.json` and `import()` them when the visitor picks that language (keep FR/EN inline as default). Keep the prerender (`scripts/prerender.mjs`) working: prerendered pages must still contain the right language text for SEO.
   - Pages rarely visited (Bitcoin guide, B2B, creator form, legal pages) → `React.lazy(() => import("./pages/X.jsx"))` + `<Suspense fallback={...}>`. Only worth it once App.jsx is split into files; do not split a 7 000-line file in one go — move one page at a time.
3. **Import directly, not through "index" barrel files** of big libraries (`import x from "lib/x"` instead of `import { x } from "lib"`), so Vite ships only what is used.
4. **Defer third-party scripts.** Analytics, chat, pixels load with `defer`/`async` or after first interaction, and **only after cookie consent** when they need it (see rgpd-shop). Vercel Web Analytics is already `defer` in `index.html`.
5. **Preload on intent** for perceived speed: on `pointerenter`/`focus` of a link to a lazy page, call its `import()` so the chunk is ready on click.

## 2. Waterfalls (CRITICAL)

A waterfall is awaiting things one after another that could run together.

- **Parallelise independent requests** with `Promise.all`:
  ```js
  const [stock, rates] = await Promise.all([fetch("/api/stock").then(r => r.json()), loadRates()]);
  ```
- **In `api/*.mjs` functions**, start independent work immediately and await late:
  ```js
  const stockP = readStock();            // starts now
  const body = await readBody(req);      // meanwhile
  const stock = await stockP;
  ```
  Never parallelise steps that depend on each other (validate the order *before* creating the Stripe session or BTCPay invoice; price is always recomputed server-side).
- **Await only in the branch that needs it** — check cheap synchronous conditions (empty cart, invalid email, honeypot filled) before any network call.

## 3. Re-renders (MEDIUM, but felt on phones)

Symptoms: typing in the cart, search or chatbot lags; the whole page flickers on each keystroke.

- **Never define a component inside another component.** `const Row = () => ...` inside `Cart` creates a new component type every render: React remounts it, loses input focus and state. Move it to top level and pass props.
- **Derive values during render**, not with `useEffect` + `setState` (totals, counts, "free shipping in X €" are computed from the cart directly).
- **Functional setState** when the new value depends on the old: `setQty(q => q + 1)`.
- **Lazy initial state** for expensive or storage reads: `useState(() => readCart())`, not `useState(readCart())`.
- **Keep typing responsive** on heavy filtering (search across products/FAQ): `const q = useDeferredValue(query)` or `startTransition`.
- **Split big contexts**: a context holding cart + language + currency re-renders every consumer when any of them changes. Separate contexts, or pass only what is needed.
- `React.memo` only on components measured as expensive (product grid cards with images), not everywhere; don't memo simple primitives.
- Use refs, not state, for values that change very often but don't need re-render (scroll position, drag offset of the product sheet, tilt angle).

## 4. Rendering (MEDIUM)

- **Long lists** (FAQ, veille articles, glossary): `content-visibility: auto; contain-intrinsic-size: 0 120px;` on each item lets the browser skip off-screen layout.
- **Hoist static JSX/data** (legal text blocks, icon SVGs, zone tables) outside components so they are not rebuilt each render.
- **Conditional rendering**: `{count > 0 ? <Badge n={count}/> : null}`, not `{count && ...}` (renders a stray "0" in the cart badge).
- **Images**: keep the existing `webpFor` + `srcSet` + `width`/`height` + `loading="lazy"`; the main hero/product image above the fold gets `loading="eager"` and `fetchpriority="high"`. Videos in `public/` must never autoplay large files on mobile: use `preload="none"` or `metadata`, a poster image, and the `/m/` mobile versions.
- **Resource hints**: `<link rel="preconnect">` for a third-party origin used on first paint (e.g. a font host, if one is kept after consent rules); remove hints for origins no longer used.
- **Scripts**: `defer` or `type="module"`; never a blocking `<script>` in `<head>`.
- **SVG animations**: animate a wrapper `<div>`/`<g>` with `transform`/`opacity`, respect `prefers-reduced-motion` (already in place — keep it when adding motion; see 3d-motion).

## 5. Client data and storage (MEDIUM)

- **Version and minimise localStorage** (cart, language, consent): key with a version (`novalyx_cart:v2`), store only ids/sizes/quantities — never prices as truth (the API recomputes), never personal data beyond what's needed, wrap every read/write in `try/catch` (private mode throws). Add a small migration when the format changes so old carts don't crash the page.
- **One global listener per event** (scroll, resize, keydown) shared by components, added with `{ passive: true }` for scroll/touch.
- Cache repeated lookups in a `Map`/`Set` built once (product by slug, variant by size) instead of `array.find` inside loops.

## 6. JavaScript micro-optimisations (LOW — only in hot loops)

Early return; build a `Map` for repeated lookups; combine `filter().map()` into one pass; hoist `RegExp` out of loops; loop for min/max instead of sort; defer non-urgent work with `requestIdleCallback` (with a `setTimeout` fallback for Safari).

## 7. Output format

When reviewing, report in this form, most impactful first, readable on a phone:

```
[CRITIQUE] src/App.jsx:2 — veille.json (~188 Ko brut) importé au démarrage alors que seule la page Veille l’utilise
→ charger avec import() à l'ouverture de la page. Gain estimé : −X Ko JS initial (mesuré par npm run build).
```

Give the measured before/after numbers when a change is made. Never present an estimate as a measurement.
