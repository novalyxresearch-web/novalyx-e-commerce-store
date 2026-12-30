/* Après « vite build » : écrit une page HTML par adresse (accueil, catalogue, chaque produit…)
   avec son titre, sa description, son adresse canonique et son contenu, + sitemap.xml.
   Le site reste le même pour les visiteurs : React reprend la main dès le chargement. */
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const DIST = path.resolve("dist");
const ssr = await import(pathToFileURL(path.resolve("dist-ssr/entry-server.js")).href);
const { render, getSeo, productSeo, pageUrl, parsePath, PRODUCTS, ROUTES, CONFIG, COAS, photoFor, AVAILABLE, STOCK_SIZES } = ssr;
const imgFor = (p) => { const f = photoFor(p.id, p.variants[0].size); return f && fs.existsSync(path.join(DIST, f)) ? SITE + f : SITE + "/og-image.jpg"; };
const tpl = fs.readFileSync(path.join(DIST, "index.html"), "utf8");
const esc = (t) => String(t).replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const SITE = CONFIG.SITE_URL.replace(/\/$/, "");
const NOINDEX = new Set([]);   // pages à ne pas proposer à Google (aucune pour l'instant)

const routes = [...Object.values(ROUTES), ...PRODUCTS.map((p) => "/produit/" + encodeURIComponent(p.id))];

const productLd = (p) => {
  const prices = p.variants.map((v) => v.price);
  const coa = COAS[p.id];
  return {
    "@context": "https://schema.org", "@type": "Product",
    name: p.name, sku: p.id, brand: { "@type": "Brand", name: "Novalyx Research" },
    description: productSeo(p, "FR")[1],
    image: imgFor(p),
    url: SITE + "/produit/" + encodeURIComponent(p.id),
    offers: { "@type": "AggregateOffer", priceCurrency: "EUR", lowPrice: Math.min(...prices), highPrice: Math.max(...prices), offerCount: prices.length,
      url: SITE + "/produit/" + encodeURIComponent(p.id), itemCondition: "https://schema.org/NewCondition",
      // « En stock » seulement pour les formats réellement en stock au moment du build (le reste est « à venir »).
      availability: AVAILABLE.includes(p.id) && (!STOCK_SIZES[p.id] || p.variants.some((v) => STOCK_SIZES[p.id].includes(v.size))) ? "https://schema.org/InStock" : "https://schema.org/OutOfStock",
      seller: { "@type": "Organization", name: "Novalyx Research", url: SITE + "/" } },
    ...(coa ? { additionalProperty: [{ "@type": "PropertyValue", name: "Pureté HPLC (Janoshik)", value: coa.purity + " %" }] } : {}),
  };
};

/* Fil d'Ariane (Accueil › Catalogue › Produit) : Google l'affiche à la place de l'adresse dans ses résultats. */
const crumbLd = (p) => ({
  "@context": "https://schema.org", "@type": "BreadcrumbList",
  itemListElement: [
    { "@type": "ListItem", position: 1, name: "Accueil", item: SITE + "/" },
    { "@type": "ListItem", position: 2, name: "Catalogue", item: SITE + "/catalogue" },
    { "@type": "ListItem", position: 3, name: p.name, item: SITE + "/produit/" + encodeURIComponent(p.id) },
  ],
});

/* Accueil : qui est Novalyx (Organization) + le site (WebSite), pour la fiche de marque dans Google. */
const siteLd = {
  "@context": "https://schema.org",
  "@graph": [
    { "@type": "Organization", "@id": SITE + "/#org", name: "Novalyx Research", url: SITE + "/", logo: SITE + "/icon-512.png", email: "contact@novalyxresearch.com", address: { "@type": "PostalAddress", addressLocality: "Paris", addressCountry: "FR" } },
    { "@type": "WebSite", "@id": SITE + "/#site", name: "Novalyx Research", url: SITE + "/", inLanguage: "fr", publisher: { "@id": SITE + "/#org" } },
  ],
};

const today = new Date().toISOString().slice(0, 10);
let n = 0;
for (const route of routes) {
  const { page, product } = parsePath(route);
  const [title, desc] = product ? productSeo(product, "FR") : getSeo(page, "FR");
  const url = pageUrl(page, product);
  let html = render(route);
  let head = tpl
    .replace(/<title>[^<]*<\/title>/, `<title>${esc(title)}</title>`)
    .replace(/(<meta name="description" content=")[^"]*"/, `$1${esc(desc)}"`)
    .replace(/(<link rel="canonical" href=")[^"]*"/, `$1${url}"`)
    .replace(/(<meta property="og:url" content=")[^"]*"/, `$1${url}"`)
    .replace(/(<meta property="og:title" content=")[^"]*"/, `$1${esc(title)}"`)
    .replace(/(<meta property="og:description" content=")[^"]*"/, `$1${esc(desc)}"`)
    .replace(/(<meta name="twitter:title" content=")[^"]*"/, `$1${esc(title)}"`)
    .replace(/(<meta name="twitter:description" content=")[^"]*"/, `$1${esc(desc)}"`);
  if (product) head = head.replace(/(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*"/g, `$1${imgFor(product)}"`).replace(/\s*<meta property="og:image:(?:width|height|alt)"[^>]*>/g, "");
  if (product) head = head.replace("</head>", `  <script type="application/ld+json">${JSON.stringify(productLd(product)).replace(/</g, "\\u003c")}</script>\n  </head>`);
  if (product) head = head.replace("</head>", `  <script type="application/ld+json">${JSON.stringify(crumbLd(product)).replace(/</g, "\\u003c")}</script>\n  </head>`);
  if (route === "/lire-un-coa" || route === "/verifier-un-vendeur") head = head.replace("</head>", `  <script type="application/ld+json">${JSON.stringify({ "@context": "https://schema.org", "@type": "Article", headline: title.replace(/ \| Novalyx.*$/, ""), description: desc, inLanguage: "fr", url, image: SITE + "/og-image.jpg", datePublished: "2026-12-30", dateModified: today, author: { "@type": "Organization", name: "Novalyx Research", url: SITE + "/" }, publisher: { "@type": "Organization", name: "Novalyx Research", logo: { "@type": "ImageObject", url: SITE + "/icon-512.png" } } }).replace(/</g, "\\u003c")}</script>\n  </head>`);
  if (route === "/") head = head.replace("</head>", `  <script type="application/ld+json">${JSON.stringify(siteLd).replace(/</g, "\\u003c")}</script>\n  </head>`);
  if (NOINDEX.has(route)) head = head.replace("</head>", `  <meta name="robots" content="noindex" />\n  </head>`);
  const out = head.replace('<div id="root"></div>', `<div id="root">${html}</div>`);
  const file = route === "/" ? path.join(DIST, "index.html") : path.join(DIST, decodeURIComponent(route).replace(/^\//, "") + ".html");
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, out);
  n++;
}

const sitemap = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${routes.filter((r) => !NOINDEX.has(r)).map((r) => `  <url><loc>${SITE}${r === "/" ? "/" : r}</loc><lastmod>${today}</lastmod></url>`).join("\n")}
</urlset>
`;
fs.writeFileSync(path.join(DIST, "sitemap.xml"), sitemap);
/* IndexNow : à chaque mise en ligne (production Vercel), on prévient Bing, ChatGPT/Copilot, Yandex… que les pages ont changé.
   La clé est publiée dans public/<clé>.txt. Une erreur ici ne bloque jamais la mise en ligne. */
const INDEXNOW_KEY = "53fa60a07357d4430576423c5ea1ef65";
if (process.env.VERCEL_ENV === "production") {
  try {
    const host = new URL(SITE).host;
    const r = await fetch("https://api.indexnow.org/indexnow", {
      method: "POST", headers: { "Content-Type": "application/json; charset=utf-8" },
      body: JSON.stringify({ host, key: INDEXNOW_KEY, keyLocation: `${SITE}/${INDEXNOW_KEY}.txt`, urlList: routes.filter((r) => !NOINDEX.has(r)).map((r) => SITE + (r === "/" ? "/" : r)) }),
      signal: AbortSignal.timeout(8000),
    });
    console.log("IndexNow :", r.status);
  } catch (e) { console.log("IndexNow ignoré :", e.message); }
}
fs.rmSync(path.resolve("dist-ssr"), { recursive: true, force: true });
console.log(`prerender : ${n} pages + sitemap.xml`);
