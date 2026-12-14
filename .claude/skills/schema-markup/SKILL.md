---
name: schema-markup
description: "Use when adding, fixing or checking JSON-LD structured data on the Novalyx, Aqualyx or Glykéa shops: Product, Offer, shipping and returns, Organization, WebSite, BreadcrumbList, FAQ, ItemList, rich result eligibility, Search Console errors. No fake reviews or ratings."
---

# Schema markup (données structurées JSON-LD)

Adapted from coreyhaines31/marketingskills `skills/schema` (MIT, © Corey Haines), rewritten standalone for Novalyx/Aqualyx/Glykéa: e-commerce JSON-LD examples inlined, SaaS types removed, no review/rating markup unless real.

Answer the user in French unless he asks otherwise. JSON-LD property names stay in English; text values are in the page's language.

## Core principles

1. **Accuracy first.** Markup describes what is visible on the page, nothing more. Price, stock, name, images, return policy: identical to the page and to the CGV.
2. **JSON-LD only**, in the prerendered HTML (`<head>` or end of `<body>`). On a React/Vite SPA, make sure the prerender step outputs it; markup injected only after client JS may be missed by some crawlers.
3. **Google features ≠ schema.org validity.** A type can be valid schema.org and still earn no Google rich result. Check Google's current "search gallery" before promising an appearance.
4. **Validate** every template before deploying, and watch Search Console reports after.

## Before writing markup

Ask or check:
1. Page type (home, category, product, guide, FAQ, contact).
2. Data available: SKU, GTIN/EAN (if the product really has one), brand, price, stock, images, shipping rates, returns window.
3. Existing markup (view source, search for `application/ld+json`), and Search Console errors.
4. How pages are built (React components, prerender script, static HTML).

## What fits each page of a shop

| Page | Types | Google appearance (check current status) |
|---|---|---|
| Home | `Organization` (or `OnlineStore`), `WebSite` | Logo, site name |
| Category | `BreadcrumbList`, optional `ItemList` of product URLs | Breadcrumbs |
| Product | `Product` + `Offer` (+ shipping, returns), `BreadcrumbList` | Product snippets, merchant listings |
| Guide / blog | `Article`/`BlogPosting`, `BreadcrumbList` | Article info |
| FAQ page | `FAQPage` (semantic only) | No FAQ rich result any more |
| Contact / about | `Organization` with `contactPoint` | Knowledge panel signals |

Status notes from the source, to re-check before relying on them: Google stopped showing FAQ rich results in 2026 (FAQPage still valid schema.org, may help other consumers but gives no Google rich result); HowTo rich results were retired in 2023; the sitelinks search box was retired in 2024 (`WebSite` still helps with site name). Don't add markup just to chase a retired appearance, and don't treat a missing report for a retired feature as an error.

## Examples (replace every `<…>` with real data; never ship a placeholder)

### Organization (home page)

```json
{
  "@context": "https://schema.org",
  "@type": "OnlineStore",
  "@id": "https://<domaine>/#organization",
  "name": "<Nom de la marque>",
  "url": "https://<domaine>/",
  "logo": "https://<domaine>/<logo>.png",
  "description": "<Une phrase factuelle, identique à la page À propos>",
  "email": "<contact@domaine>",
  "contactPoint": {
    "@type": "ContactPoint",
    "contactType": "customer service",
    "email": "<contact@domaine>",
    "availableLanguage": ["French", "English"]
  },
  "sameAs": [
    "https://www.tiktok.com/@<compte>",
    "https://www.instagram.com/<compte>"
  ],
  "hasMerchantReturnPolicy": {
    "@type": "MerchantReturnPolicy",
    "applicableCountry": "FR",
    "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
    "merchantReturnDays": 14,
    "returnMethod": "https://schema.org/ReturnByMail",
    "returnFees": "https://schema.org/ReturnFeesCustomerResponsibility"
  }
}
```

`OnlineStore` is a subtype of `Organization`; plain `Organization` is fine too. Only list `sameAs` profiles that really exist. Return values must match the CGV (some hygiene or sealed items may be excluded from returns once opened; say so on the page and model it consistently, or leave the return policy out rather than misstate it). For Novalyx and Aqualyx, if selling mostly to professionals, use the policy that actually applies to them.

### WebSite (home page)

```json
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "@id": "https://<domaine>/#website",
  "name": "<Nom de la marque>",
  "url": "https://<domaine>/",
  "inLanguage": "fr-FR",
  "publisher": { "@id": "https://<domaine>/#organization" }
}
```

### Product + Offer (product page)

Example shape for a Glykéa-type supply:

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "@id": "https://<domaine>/produits/<slug>#product",
  "name": "<Nom exact affiché sur la page>",
  "description": "<Description visible, factuelle, sans allégation santé>",
  "image": [
    "https://<domaine>/products/<photo-reelle-1>.jpg",
    "https://<domaine>/products/<photo-reelle-2>.jpg"
  ],
  "sku": "<SKU>",
  "gtin13": "<EAN si le produit en a un, sinon supprimer la ligne>",
  "brand": { "@type": "Brand", "name": "<Marque>" },
  "offers": {
    "@type": "Offer",
    "url": "https://<domaine>/produits/<slug>",
    "priceCurrency": "EUR",
    "price": "<19.90>",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition",
    "seller": { "@id": "https://<domaine>/#organization" },
    "shippingDetails": {
      "@type": "OfferShippingDetails",
      "shippingRate": { "@type": "MonetaryAmount", "value": "<4.90>", "currency": "EUR" },
      "shippingDestination": { "@type": "DefinedRegion", "addressCountry": "FR" },
      "deliveryTime": {
        "@type": "ShippingDeliveryTime",
        "handlingTime": { "@type": "QuantitativeValue", "minValue": 0, "maxValue": 1, "unitCode": "DAY" },
        "transitTime": { "@type": "QuantitativeValue", "minValue": 2, "maxValue": 4, "unitCode": "DAY" }
      }
    }
  }
}
```

Notes:
- `price` uses a dot as decimal separator, no currency symbol. It is the price incl. VAT shown to the visitor.
- `availability` follows real stock: `InStock`, `OutOfStock`, `PreOrder`, `BackOrder`. Update it when stock changes (from the same data source as the page).
- `priceValidUntil` only if a price really ends on a date (a real promotion). No fake end dates.
- Several sizes or strengths: either one `Product` per URL, or `ProductGroup` with `hasVariant` and `variesBy` if variants share one page. Keep it consistent with site-architecture choices.
- Free shipping threshold or several zones: add one `OfferShippingDetails` per real rule.
- Images: real product photos only, crawlable, same as on the page.

**Novalyx specifics**: type stays `Product` (never `Drug`, `MedicalEntity`, `DietarySupplement`, never health properties like `indication` or `dosageForm` aimed at humans). The `description` includes the Research Use Only statement. Don't add `audience` suggesting patients or athletes. Note that Google Merchant/Shopping policies may refuse such products regardless of markup.

**Aqualyx specifics**: `Product`, factual specs (volume, composition, grade) in `description` or `additionalProperty` (`PropertyValue`), no medical or injection use.

**Glykéa specifics**: `Product`, describe the supply (dimensions, material, quantity per pack, compatibility only if verified). No claims about glucose, dosing or health outcomes in any property.

### BreadcrumbList (category and product pages)

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://<domaine>/" },
    { "@type": "ListItem", "position": 2, "name": "<Catégorie>", "item": "https://<domaine>/<categorie>" },
    { "@type": "ListItem", "position": 3, "name": "<Produit>" }
  ]
}
```

The trail must match the visible breadcrumb and the URL hierarchy. The last item may omit `item`.

### ItemList (category page, optional)

```json
{
  "@context": "https://schema.org",
  "@type": "ItemList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "url": "https://<domaine>/produits/<slug-1>" },
    { "@type": "ListItem", "position": 2, "url": "https://<domaine>/produits/<slug-2>" }
  ]
}
```

### FAQPage (visible FAQ only)

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "<Question exacte affichée>",
      "acceptedAnswer": { "@type": "Answer", "text": "<Réponse exacte affichée>" }
    }
  ]
}
```

Optional, semantic only (no Google rich result). The Q&A must be visible on the page, word for word. No medical advice in answers (Glykéa), no human-use answers (Novalyx).

### Combining on one page with @graph

```json
{
  "@context": "https://schema.org",
  "@graph": [
    { "@type": "OnlineStore", "@id": "https://<domaine>/#organization", "name": "<Marque>", "url": "https://<domaine>/" },
    { "@type": "WebSite", "@id": "https://<domaine>/#website", "url": "https://<domaine>/", "publisher": { "@id": "https://<domaine>/#organization" } },
    { "@type": "BreadcrumbList", "itemListElement": [] }
  ]
}
```

Use `@id` references so the organization is defined once and reused.

## Reviews and ratings: strict rules

- **No `Review` or `AggregateRating` markup unless** the reviews are real, from real buyers, shown on the same page, and the numbers are computed from them (not typed in). Never hardcode "4.8 / 127 avis".
- No markup of reviews copied from elsewhere, written by the brand, or selected to hide negatives.
- Google ignores self-serving review stars on `Organization`/`LocalBusiness` about the business itself; don't add them.
- French law requires telling visitors whether reviews are checked and how (Code de la consommation, art. L111-7-2). The markup can't be more favourable than that reality.
- No reviews yet → simply leave rating properties out. A product snippet can still show price and availability.

## Implementation in this stack (React/Vite, prerendered, Vercel)

- Build the JSON-LD object from the same product data the page renders (one source of truth), then serialize it.
- Escape `<` when embedding: `JSON.stringify(data).replace(/</g, '\\u003c')` inside `<script type="application/ld+json">`. This prevents a product text from closing the script tag.
- Confirm the prerendered HTML file of a product page contains the script (view source, not DevTools elements).
- One component per type (`<ProductJsonLd>`, `<BreadcrumbJsonLd>`) keeps it maintainable.
- English pages get their own JSON-LD in English, with the English URL; prices in EUR unless the site really sells in another currency.

## Validation and testing

- Google Rich Results Test: for features Google currently supports (product, breadcrumb, organization logo).
- Schema.org validator: for general validity, any type.
- Search Console: Merchant listings, Product snippets, Breadcrumbs reports; fix errors first, then review warnings.

Common errors: missing `offers`/`price` on a product; price with a comma or "€"; relative URLs (use absolute); dates not ISO 8601; markup that contradicts the page (stock, price); placeholders left in production.

## Output format

Deliver, in French:
1. Which types go on which page template, and why.
2. Full JSON-LD per template, with every field mapped to its data source in the code.
3. Checklist:
   - [ ] Every value matches the visible page and the CGV
   - [ ] No review/rating markup unless real and visible
   - [ ] Guardrail check done (RUO wording, no medical/health claims)
   - [ ] Passes schema.org validator; supported features pass Rich Results Test
   - [ ] Present in prerendered HTML
   - [ ] Search Console monitored after release

## Guardrails

- Novalyx: RUO statement in descriptions; no human-use, dosing, health, fitness or anti-aging properties or wording.
- Aqualyx: no medical/injection claims in any property.
- Glykéa: supplies only; no blood-sugar, dosing, health-outcome claims or medical advice.
- No fake ratings, reviews, prices, discount end dates, stock levels or certifications.
