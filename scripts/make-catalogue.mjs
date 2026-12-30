/* Catalogue PDF (FR + EN) généré depuis les données du site : mêmes produits, mêmes prix, même statut.
   À relancer après chaque changement de prix ou de produit :  node scripts/make-catalogue.mjs
   (écrit public/novalyx-catalogue.pdf et public/novalyx-catalogue-en.pdf ; besoin de Playwright/Chromium en local) */
import { execSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { createRequire } from "node:module";

const OUT = path.resolve("dist-cat");
execSync(`npx vite build --ssr src/entry-server.jsx --outDir ${OUT} --logLevel error`, { stdio: "inherit" });
const m = await import(pathToFileURL(path.join(OUT, "entry-server.js")).href);
const { PRODUCTS, NAME_FR, PRODUCT_FR, AVAILABLE, STOCK_SIZES, CATEGORY_ORDER, CAT_DESC, visVariants, COAS } = m;

const esc = (t) => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const eur = (n, FR) => FR ? n.toLocaleString("fr-FR", { minimumFractionDigits: 0 }) + " €" : "€" + n.toLocaleString("en-GB");
const size = (s, FR) => { const t = s.replace(/(\d)(mg|ml)/g, "$1 $2"); return FR ? t.replace("total", "au total") : t; };
const fontB64 = (f) => fs.readFileSync("/usr/share/fonts/truetype/google-fonts/" + f).toString("base64");
const FONTS = [["400", "Poppins-Regular.ttf"], ["500", "Poppins-Medium.ttf"], ["700", "Poppins-Bold.ttf"]]
  .map(([w, f]) => `@font-face{font-family:Poppins;font-weight:${w};src:url(data:font/ttf;base64,${fontB64(f)})}`).join("");

const page = (FR) => {
  const T = (fr, en) => (FR ? fr : en);
  const name = (p) => (FR && NAME_FR[p.id]) || p.name;
  const comp = (p) => { const c = p.commonSpecs.find((s) => s.label === "Composition"); return c ? c.value.replace(/-/g, "\u2011").replace(/ \+ /g, " +\u00a0") : ""; };
  const rows = (c) => PRODUCTS.filter((p) => p.category === c).flatMap((p) => visVariants(p).map((v) => {
    const stock = AVAILABLE.includes(p.id) && (!STOCK_SIZES[p.id] || STOCK_SIZES[p.id].includes(v.size));
    const coa = COAS[p.id] && stock ? ` · COA Janoshik ${String(COAS[p.id].purity).replace(".", FR ? "," : ".")} %` : "";
    return `<tr><td class="n">${esc(name(p))}${comp(p) ? `<small>${esc(comp(p))}</small>` : ""}</td><td>${esc(size(v.size, FR))}</td>
      <td class="pr">${eur(v.price, FR)}</td><td class="pv">${eur(Math.round(v.price) / 10, FR)}</td>
      <td class="${stock ? "ok" : "soon"}">${stock ? T("En stock · expédié sous 24 h", "In stock · ships within 24 h") : T("À venir", "Coming soon")}${coa}</td></tr>`;
  })).join("");
  const cats = CATEGORY_ORDER.filter((c) => PRODUCTS.some((p) => p.category === c));
  const blocks = cats.map((c) => `<section><h2>${esc(FR ? PRODUCT_FR[c] || c : c)}</h2><p class="d">${esc(CAT_DESC[c] ? CAT_DESC[c][FR ? 0 : 1] : "")}</p>
    <table><thead><tr><th>${T("Produit", "Product")}</th><th>${T("Format du flacon", "Vial size")}</th><th class="pr">${T("Prix du kit", "Kit price")}</th><th class="pv">${T("Soit / flacon", "Per vial")}</th><th>${T("Disponibilité", "Availability")}</th></tr></thead><tbody>${rows(c)}</tbody></table></section>`).join("");
  const today = new Date().toLocaleDateString(FR ? "fr-FR" : "en-GB", { day: "numeric", month: "long", year: "numeric" });
  return `<!doctype html><html lang="${FR ? "fr" : "en"}"><head><meta charset="utf-8"><style>${FONTS}
  @page{size:A4;margin:16mm 14mm 16mm}
  *{box-sizing:border-box}body{font-family:Poppins;color:#2A0F1C;font-size:10pt;margin:0}
  header{display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:10px;border-bottom:2px solid #7A1F45}
  .logo b{display:block;font-size:22pt;letter-spacing:.32em;font-weight:600}.logo span{font-size:7.5pt;letter-spacing:.3em;color:#7A1F45;font-weight:500}
  .t{text-align:right}.t b{font-size:15pt;display:block}.t span{font-size:8.5pt;color:#6A6164}
  .note{background:#FAEDEB;border-left:3px solid #7A1F45;padding:9px 12px;margin:14px 0 6px;font-size:8.5pt;line-height:1.5;border-radius:4px}
  section{break-inside:avoid;margin-top:16px}h2{font-size:12.5pt;margin:0;color:#7A1F45}.d{margin:1px 0 6px;color:#6A6164;font-size:8.5pt}
  table{width:100%;border-collapse:collapse;font-size:9pt;table-layout:fixed}th:nth-child(1){width:29%}th:nth-child(2){width:18%}th:nth-child(3){width:14%}th:nth-child(4){width:13%}th:nth-child(5){width:26%}th.pv{color:#E8CFD4}th{background:#2A0F1C;color:#fff;text-align:left;padding:6px 8px;font-weight:500;font-size:8pt}
  td{padding:6px 8px;border-bottom:1px solid #EBD8D7;vertical-align:top}td.n{font-weight:600;width:30%}td small{display:block;font-weight:400;color:#6A6164;font-size:7.5pt}
  .pr{text-align:right;font-weight:600;white-space:nowrap}.pv{text-align:right;color:#6A6164;white-space:nowrap}td.ok{color:#7A1F45;font-weight:600}td.soon{color:#6A6164}
  footer{margin-top:18px;font-size:8pt;color:#6A6164;line-height:1.5}
  </style></head><body>
  <header><div class="logo"><b>NOVALYX</b><span>RESEARCH · PARIS</span></div><div class="t"><b>${T("Catalogue", "Catalogue")} 2027</b><span>${T("Vente en gros · kits de 10 flacons", "Wholesale · kits of 10 vials")} · ${T("mis à jour le", "updated")} ${today}</span></div></header>
  <div class="note">${T("Usage recherche en laboratoire uniquement. Non destiné à la consommation humaine ou vétérinaire. Chaque prix est celui d'un <b>kit de 10 flacons</b>. Prix en euros, TVA non applicable (art. 293 B du CGI). Livraison en sus, calculée au panier. Chaque lot est analysé par Janoshik (identité, pureté, quantité) et son rapport est publié sur le site.",
    "For laboratory research use only. Not for human or veterinary use. Each price is for a <b>kit of 10 vials</b>. Prices in euros, VAT not applicable (art. 293 B CGI). Shipping extra, calculated at checkout. Every batch is analysed by Janoshik (identity, purity, net content) and its report is published on the site.")}</div>
  ${blocks}
  <footer>${T("Commander et voir les rapports d'analyse", "Order and view the analysis reports")} : <b>novalyxresearch.com</b> · contact@novalyxresearch.com<br>${T("Prix et disponibilités susceptibles d'évoluer ; le site fait foi.", "Prices and availability may change; the website prevails.")}</footer>
  </body></html>`;
};

const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const b = await chromium.launch();
for (const [FR, file] of [[true, "public/novalyx-catalogue.pdf"], [false, "public/novalyx-catalogue-en.pdf"]]) {
  const pg = await b.newPage();
  await pg.setContent(page(FR), { waitUntil: "load" });
  await pg.pdf({ path: file, format: "A4", printBackground: true, preferCSSPageSize: true });
  console.log("écrit", file);
}
await b.close();
fs.rmSync(OUT, { recursive: true, force: true });
