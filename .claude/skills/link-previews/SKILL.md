---
name: link-previews
description: Use when a Novalyx, Aqualyx or Glykéa link shared on WhatsApp, Telegram, Instagram/TikTok bio, Facebook, LinkedIn, X, iMessage or Discord shows the wrong picture, no picture, an old title or the home page instead of the product, or when adding a page, product or guide that will be shared (Open Graph og:title/og:description/og:image/og:url, twitter:card). Checks the tags written by scripts/prerender.mjs, the share image, and the brand limits of what a preview may say.
---

<!--
Adapted from kostja94/marketing-skills — skills/seo/on-page/open-graph (MIT License, © kostja94).
Rewritten for the Novalyx / Aqualyx / Glykéa shops (React 18 + Vite, scripts/prerender.mjs, Vercel),
with French messaging-app context and brand guardrails (RUO for Novalyx, no health claims for Glykéa).
Next.js example and companion-repo links removed.
-->

# Link previews (Open Graph) — what people see when a link is shared

Most of the founder's traffic comes from links shared on a phone (TikTok bio, WhatsApp, Telegram,
Instagram DMs). The preview card — picture, title, one line — is the first impression, and it is built
by bots that **do not run JavaScript**: they only read the first HTML. Tags added by React after load
are invisible to them.

## 1. How it works on this repo

- `index.html` holds the default tags (home page): `og:type`, `og:site_name`, `og:locale` (fr_FR),
  `og:url`, `og:title`, `og:description`, `og:image` (`/og-image.jpg?v=2`, 1200×630) with width/height/alt,
  and `twitter:card=summary_large_image` + twitter title/description/image.
- `scripts/prerender.mjs` copies that head for every route and replaces title, description, canonical,
  `og:url`, `og:title`, `og:description`, twitter title/description with the page's `getSeo` /
  `productSeo` values. On product pages it also swaps `og:image`/`twitter:image` for the product photo
  (`photoFor`, falls back to `/og-image.jpg`) and removes the generic width/height/alt.
- So: **to change a page's preview text, change its SEO title/description** (getSeo / productSeo in
  src/App.jsx); to change a product's picture, change its photo (see product-images, add-product).

## 2. Required tags on every shareable page

| Tag | Rule |
| --- | --- |
| `og:title` | short, clear in a chat; same page identity as the `<title>` (may be shorter) |
| `og:type` | `website` (pages, products), `article` for guides |
| `og:image` | absolute `https://` URL, real photo of the real product or brand visual; ideally 1200×630 (1.91:1), JPG/PNG, under ~1 MB; WhatsApp wants it small (< ~600 KB) and fast |
| `og:url` | exactly the canonical URL (no UTM, no trailing slash) |
| `og:description` | one accurate sentence, under ~150 characters so it isn't cut mid-word |
| recommended | `og:site_name`, `og:locale`, `og:image:width/height/alt` when the image size is known, `twitter:card=summary_large_image` |

Common mistakes to look for: relative image URL, image missing or 404, square or tall photo cropped badly
in the 1.91:1 frame, description cut with "…" in the middle of a claim, `og:url` still pointing to the
home page, same generic image on every page when a product photo exists, placeholder text.

## 3. Brand limits — a preview is advertising too

- **Novalyx**: the card must read as a research supplier. Keep "Usage recherche uniquement"/"for research
  use only" framing where space allows; never a body/weight-loss/performance promise, dose, before/after or
  human-use image. Product previews show the vial/kit photo, not people.
- **Glykéa**: no health claim (no "contrôle la glycémie", "soulage", "guérit"); describe the product
  (seringues, lingettes, patchs de maintien pour capteur, pochette isotherme). No medical imagery that
  suggests a treatment effect.
- **Aqualyx**: lab-water wording only (stérile/bactériostatique, usage laboratoire), no injection-use promise.
- No fake urgency or price in the preview unless it is always true (previews are cached for days: a price
  or "−20 %" in the image goes stale). Prefer no price in images.

## 4. Check a page's preview (from any machine)

```bash
U=https://novalyxresearch.com/produit/glp3rt
curl -sL "$U" | grep -oE '<meta (property|name)="(og|twitter):[^>]*>'
curl -sI "$(curl -sL "$U" | grep -oE 'og:image" content="[^"]*' | cut -d'"' -f3)" | grep -iE '^HTTP|content-type|content-length'
```

Then check: image returns 200 and `image/jpeg|png`, size reasonable, title/description match the page,
`og:url` = canonical. To see the real card: Facebook Sharing Debugger
(https://developers.facebook.com/tools/debug/ — also refreshes WhatsApp/Instagram cache via Meta),
LinkedIn Post Inspector (https://www.linkedin.com/post-inspector/). On a phone, the quick test is to send
the link to yourself on WhatsApp/Telegram.

**Caches**: apps keep the old card for days. After changing an image, change its file name or add
`?v=3` to the URL (as done for `/og-image.jpg?v=2`), then re-scrape in the Facebook debugger.
Telegram: send the link to @WebpageBot to refresh.

## 5. When adding a page or product

1. Give it its own `getSeo`/`productSeo` title + description (FR, then EN for the EN copy).
2. Make sure the route is in `ROUTES` (or `PRODUCTS`) so prerender.mjs writes its HTML; a page that
   only exists client-side shares as the home page.
3. Product: a clean photo exists for its first variant (`photoFor(id, variants[0].size)`), otherwise the
   preview falls back to the generic image — acceptable, but say so.
4. Guides: consider `og:type=article` (needs a small change in prerender.mjs — propose, don't do it unasked).
5. After deploy, run the §4 check and send the link to yourself.

## 6. Guardrails

- Don't edit index.html head tags, prerender.mjs or images without the founder's go-ahead; propose the
  change with before/after text.
- Never use a picture that isn't the real product, a competitor's photo, or an AI image presented as the
  product.
- Keep Open Graph text consistent with the page: it may be worded differently, never promise more.

## Primary references

- The Open Graph protocol: https://ogp.me/
- Meta — Sharing Debugger and webmaster guide: https://developers.facebook.com/docs/sharing/webmasters/
- X — Cards markup: https://developer.x.com/en/docs/x-for-websites/cards/overview/markup
- LinkedIn Post Inspector: https://www.linkedin.com/post-inspector/

Related skills: indexing-rendering, product-images, copywriting, schema-markup, social, add-product.
