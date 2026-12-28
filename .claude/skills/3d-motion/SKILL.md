---
name: 3d-motion
description: Use when adding depth, 3D or motion effects to the Novalyx, Aqualyx or Glykéa shops (React/Vite on Vercel): tilt on product cards and photos, a subtle animated 3D background behind the hero, a small rotating pseudo-3D illustration (molecule, vial, logo node), parallax, scroll motion — or when the founder asks for a site that "wows" or "choque". Lightweight libraries only (Vanilla-Tilt, Vanta.js, Zdog) or plain CSS 3D, with strict performance, accessibility and brand limits.
---

<!-- Adapted from "lightweight-3d-effects" in freshtechbro/claudedesignskills (MIT licence, https://github.com/freshtechbro/claudedesignskills).
Rewritten for a React/Vite shop on Vercel with a single App.jsx, a rose/bordeaux palette and phone-first visitors: CDN <script> tags, generator scripts and long API dumps removed; npm installs, lazy loading, prefers-reduced-motion and product-photo rules added. Works standalone. Answer the founder in French. -->

# 3D & motion for the shops

Goal: the site feels alive and premium in the first second, without slowing the page, hiding the product or making text hard to read. Motion supports trust (lab, precision, real product); it never replaces it.

## 1. Pick the lightest tool that does the job

| Effect | Tool | Weight | Where it fits |
|---|---|---|---|
| Card / photo tilt with light glare | **Plain CSS + a few lines of JS** (first choice) or `vanilla-tilt` | 0–3 kB | Product cards, hero product card, COA box |
| Animated 3D background | `vanta` (+ `three`) | ~150 kB gz, **lazy-loaded only** | Hero only, desktop only |
| Small pseudo-3D illustration you can drag | `zdog` | ~10 kB gz | Molecule or logo node in hero / empty states |
| Reveal / parallax on scroll | CSS + IntersectionObserver (already in App.jsx: `useReveal`) | 0 kB | Sections |

Install from npm (`npm i vanilla-tilt`, `npm i vanta three@0.134.0`, `npm i zdog`; Vanta breaks with recent three versions, keep three pinned at 0.134), never through `<script src="https://unpkg…">`: CDN scripts break the security headers (see secure-checkout) and add a third party on a shop page.

## 2. Non-negotiable rules

- **prefers-reduced-motion**: every effect turns off (static fallback) when the visitor asks for less motion. The existing CSS already does this for reveals; do the same for each new effect.
- **Phones**: no Vanta and no gyroscope tilt on phones (battery, heat, jank, iOS permission prompt). Phones get the static version or a CSS-only effect.
- **Performance budget**: the first screen must stay fast. Load Vanta/three with `import()` after the page is interactive and only if the hero is visible; destroy the effect on unmount and when the tab is hidden. Cap pixel ratio at 1.5. Check Lighthouse mobile before and after: LCP must not get worse.
- **One star per screen**: at most one animated background on the whole site (hero). Tilt on cards is fine; tilt + glare + parallax + background at once is not.
- **Readable text**: text over an animated background needs a solid or 85 %+ opaque panel behind it. Contrast AA minimum.
- **Product photos stay real**: tilt and parallax move the real photo; never replace a vial photo with a 3D model or an AI render of the product (see product-images). Label text must stay sharp: no blur, no skew above ~8°.
- **No layout shift**: reserve the size of every canvas (`width`/`height` or aspect-ratio) before it loads.

## 3. Brand settings (Novalyx)

- Colours: page `#FAEDEB`, soft `#F6E4E2`, rose `#D39AA2`, rose ink `#94505B`, bordeaux caps `#7F2F51`, ink `#2A0F1C`. In Vanta pass colours as numbers: `0x7F2F51`.
- Motion feel: slow and precise (lab), never bouncy or playful. Durations 300–600 ms, spring/ease-out, tilt max 6–8°, glare max 0.15–0.2.
- Good Vanta effects for a lab shop: `NET` (molecular network, matches the logo nodes) or `DOTS`/`CELLS` very subtle. Avoid `BIRDS`, `FOG` in bright colours, `HALO`.
- Zdog idea: the three-node logo molecule rotating slowly in the hero, draggable.
- Aqualyx / Glykéa: same rules with their own palettes; Glykéa stays calm and reassuring (health supplies), no flashy motion.

## 4. React patterns

Tilt on a card (CSS-first, no dependency):

```jsx
const useTilt = (max = 7) => {
  const ref = useRef(null);
  useEffect(() => {
    const el = ref.current; if (!el) return;
    if (matchMedia("(prefers-reduced-motion: reduce)").matches || !matchMedia("(hover: hover)").matches) return;
    const move = (e) => { const r = el.getBoundingClientRect(); const x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      el.style.transform = `perspective(900px) rotateX(${(-y * max).toFixed(2)}deg) rotateY(${(x * max).toFixed(2)}deg)`; };
    const leave = () => { el.style.transform = ""; };
    el.addEventListener("pointermove", move); el.addEventListener("pointerleave", leave);
    return () => { el.removeEventListener("pointermove", move); el.removeEventListener("pointerleave", leave); };
  }, [max]);
  return ref;
};
// CSS: .tilt{transition:transform .4s cubic-bezier(.2,.9,.25,1);transform-style:preserve-3d;will-change:transform}
```

Vanta background, lazy and safe:

```jsx
const HeroBg = () => {
  const ref = useRef(null);
  useEffect(() => {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches || innerWidth < 900) return;
    let fx, dead = false;
    Promise.all([import("three"), import("vanta/dist/vanta.net.min")]).then(([THREE, NET]) => {
      if (dead || !ref.current) return;
      fx = NET.default({ el: ref.current, THREE, color: 0x7F2F51, backgroundColor: 0xFAEDEB, points: 8, maxDistance: 18, spacing: 18, mouseControls: true, touchControls: false, scale: 1, scaleMobile: 1 });
    });
    const vis = () => document.hidden ? fx?.destroy() : null;
    document.addEventListener("visibilitychange", vis);
    return () => { dead = true; fx?.destroy(); document.removeEventListener("visibilitychange", vis); };
  }, []);
  return <div ref={ref} aria-hidden="true" style={{ position: "absolute", inset: 0, zIndex: 0 }} />;
};
```

Rules for both: the static look (no JS) must already be good; the effect is a bonus. With SSR/prerender (`entry-server.jsx`), touch `window`/`matchMedia` only inside `useEffect`.

## 5. Common pitfalls

- Two Vanta instances (e.g. on page change) → memory leak; always `destroy()`.
- Vanta colours given as strings → wrong colours; use `0xRRGGBB`.
- Tilt applied to an element that also has a CSS hover `transform` → they fight; put tilt on an inner wrapper.
- Zdog canvas without explicit size → blank or blurry.
- Motion added everywhere → the site looks like a template. One strong moment beats ten small ones (see no-ai-look).

## 6. Before shipping

- [ ] Phone and desktop screenshots (webapp-testing), FR/EN/DE/NL
- [ ] Reduced-motion check: everything static and still good
- [ ] Lighthouse mobile: LCP and CLS not worse than before
- [ ] Text over motion readable; vial labels sharp
- [ ] No CDN script added; `npm run build` passes
- [ ] Founder has seen the preview before it goes live

## Related skills

frontend-design, no-ai-look, web-design-guidelines, webapp-testing, product-images, secure-checkout.
