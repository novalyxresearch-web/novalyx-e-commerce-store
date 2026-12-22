/* ═══════════════════════════════════════════════════════════════
   Novalyx Research — création d'une facture Bitcoin (BTCPay Server)
   Fonction serveur Vercel : /api/checkout

   Le navigateur envoie seulement { items: [{ id, size, qty }], zone, lang }.
   LE PRIX EST RECALCULÉ ICI, côté serveur : le client ne peut pas le modifier.

   Variables d'environnement à créer dans Vercel (Settings → Environment Variables) :
     BTCPAY_URL       https://pay.novalyxresearch.com
     BTCPAY_STORE_ID  identifiant de la boutique BTCPay
     BTCPAY_API_KEY   clé API BTCPay (permission : créer des factures uniquement)
     SITE_URL         https://novalyxresearch.com
   ⚠ Ne jamais écrire la clé API dans ce fichier : il est public sur GitHub.

   ⚠ Les prix ci-dessous doivent rester identiques à ceux du site (App.jsx).
═══════════════════════════════════════════════════════════════ */

const PRICES = {
 "glp3rt": { "5mg": 100, "10mg": 140 },
 "ghk": { "50mg": 100 },
 "motsc": { "10mg": 150 },
 "bpc157": { "10mg": 160 },
 "tb500": { "5mg": 170 },
 "semax": { "5mg": 130 },
 "selank": { "5mg": 130 },
 "kpv": { "10mg": 130 },
 "formula03": { "70mg total": 310 },
 "formula04": { "80mg total": 380 },
 "tesamorelin": { "5mg": 230 },
 "glutathione": { "600mg": 100 }
};
// MODE GROS : chaque quantité = un KIT de 10 flacons. Pas de remise par quantité, pas de minimum.

// Produits en stock (pas de minimum). Les autres sont « sur commande » avec un minimum par format.
const IN_STOCK = ["glp3rt"];
const STOCK_SIZES = { glp3rt: ["5mg"], "bac-water": ["3ml vial"] };
const inStock = (id, size) => IN_STOCK.includes(id) && (!STOCK_SIZES[id] || STOCK_SIZES[id].includes(size));
const MIN_QTY = {"bpc157_5mg": 2, "bpc157_10mg": 2, "tb500_5mg": 3, "tb500_10mg": 3, "ghk_50mg": 2, "ghk_100mg": 2, "kpv_5mg": 2, "kpv_10mg": 2, "glp3rt_10mg": 2, "glp3rt_20mg": 2, "mazdutide_10mg": 4, "survodutide_10mg": 4, "cagrilintide_5mg": 4, "cagrilintide_10mg": 3, "tesamorelin_5mg": 4, "tesamorelin_10mg": 4, "ipamorelin_5mg": 2, "ipamorelin_10mg": 2, "sermorelin_5mg": 3, "cjc1295_10mg": 4, "nad_500mg": 3, "nad_1000mg": 3, "epitalon_10mg": 2, "epitalon_50mg": 2, "pinealon_5mg": 2, "pinealon_10mg": 2, "pinealon_20mg": 2, "motsc_10mg": 3, "motsc_40mg": 3, "ss31_10mg": 3, "ss31_50mg": 3, "thymosinalpha1_5mg": 3, "thymosinalpha1_10mg": 3, "thymalin_10mg": 3, "ll37_5mg": 3, "semax_5mg": 2, "semax_11mg": 2, "selank_5mg": 2, "selank_11mg": 2, "cerebrolysin_60mg": 2, "dsip_5mg": 2, "dsip_10mg": 2, "pt141_10mg": 3, "ara290_10mg": 3, "kisspeptin_5mg": 3, "kisspeptin_10mg": 2, "slupp322_5mg": 2, "slupp322_10mg": 2, "semaglutide_5mg": 2, "semaglutide_10mg": 2, "aod9604_5mg": 4, "aod9604_10mg": 4, "ghrp2_5mg": 2, "ghrp2_10mg": 2, "ghrp6_5mg": 2, "ghrp6_10mg": 2, "amino1mq_5mg": 2, "glutathione_600mg": 4, "glutathione_1500mg": 3, "hexarelin_5mg": 4, "formula01_10mg+10mg": 4, "formula02_5mg+5mg": 4, "formula03_70mg total": 4, "formula04_80mg total": 4, "melanotanii_10mg": 2, "melanotani_10mg": 3, "snap8_10mg": 2, "vip_5mg": 3, "vip_10mg": 3, "igf1lr3_1mg": 4, "igfdes_2mg": 3, "novalyxformula06_10mg total (BPC5+TB5)": 4, "novalyxformula06_20mg total (BPC10+TB10)": 4, "novalyxformula07cagrisema_2.5mg+2.5mg": 3, "novalyxformula07cagrisema_5mg+5mg": 4, "novalyxformula08semaxselank_10mg+10mg": 4, "novalyxformula09glp3rtcagri_5mg+5mg": 4, "dihexa_10mg": 4, "pe2228_10mg": 3, "adamax_5mg": 4, "nasemaxamidate_30mg": 4, "naselankamidate_30mg": 4, "cardiogen_20mg": 4, "cortagen_20mg": 4, "pancragen_20mg": 4, "cartalax_20mg": 4, "chonluten_20mg": 4, "ovagen_20mg": 4, "vesugen_20mg": 4, "testagen_20mg": 4, "prostamax_20mg": 4, "foxo4dri_10mg": 4, "humanin_10mg": 4, "aicar_50mg": 3, "cjc1295dac_5mg": 4, "pegmgf_2mg": 4, "hghfrag176191_5mg": 4, "ace031_1mg": 3, "eloralintide_5mg": 4, "adipotide_2mg": 3, "ahkcu_50mg": 2, "matrixyl_10mg": 2, "aceticwater_3ml": 4};

const ZONE_RATE = { FR: 7.9, OM: 14.9, EU: 16.9, CHUK: 20.9, USCA: 37.9, WORLD: 37.9 };   // Colissimo 2026 + emballage, payés par le client
const BAC_ONLY_FR = 5.9;
/* Option « Livraison sécurisée » (une seule case pour le client, quel que soit le pays) :
   - France et Outre-mer : Colissimo remis contre signature, option R2 (indemnisation 200 €) → +5 €.
   - Europe et international : la signature est déjà incluse ; on ajoute l'assurance ad valorem,
     1 € par tranche de 100 € de marchandise (avant remises), plafond 1 000 € → +1 à +10 €.
   ⚠ Garder identique à secureFee dans src/App.jsx. */
export const SIGNATURE_FR = 5;
export const secureFee = (zone, gross) => (zone === "FR" || zone === "OM") ? SIGNATURE_FR : Math.min(10, Math.max(1, Math.ceil(gross / 100)));
export const secureNote = (zone, gross) => (zone === "FR" || zone === "OM")
  ? "Colissimo CONTRE SIGNATURE, option R2 (assurée 200 €)"
  : "Colissimo International avec assurance AD VALOREM " + Math.min(1000, Math.max(100, Math.ceil(gross / 100) * 100)) + " € (signature déjà incluse)";
const FREE_SHIP_MIN = 0;            // 0 = jamais de livraison offerte (vente en gros) ; frais payés par le client selon le pays
const MAX_LINES = 30;
const MAX_QTY = 20;

const isPack = (size) => /pack/i.test(String(size));
const TIER_TOTALS = { "glp3rt|5mg": { 2: 104.99, 3: 149.99 }, "bac-water|3ml vial": { 2: 12.99, 3: 18.99 } };
const baseDisc = (q) => q >= 5 ? 0.2 : q >= 3 ? 0.15 : q >= 2 ? 0.1 : 0;
const lineTotalFor = (id, size, unit, q) => {
  return round2(unit * q);   // mode gros : prix du kit × nombre de kits, aucune remise par quantité
  if (isPack(size) || id === "kit-glp3rt") return round2(unit * q);   // le kit est déjà remisé : pas de remise par quantité en plus
  const t = TIER_TOTALS[id + "|" + size];
  if (t && t[q]) return t[q];
  let d = baseDisc(q);
  if (t && q >= 4) d = Math.max(d, ...Object.keys(t).map((k) => 1 - t[k] / (unit * Number(k))));
  return round2(unit * q * (1 - d));
};
const round2 = (n) => Math.round(n * 100) / 100;

/* Codes promo : CODE → remise sur les articles (pas sur la livraison), cumulée avec les remises par quantité.
   ⚠ Garder identique à PROMOS dans src/App.jsx. Pour supprimer un code : retirer sa ligne. */
export const PROMOS = { SHINY10: 0.10, HALLOWEEN15: 0.15, BIENVENUE10: 0.10 };
/* HALLOWEEN15 expire le 31 octobre 2026 à 23 h 59 (heure de Paris, UTC+1). */
export const PROMO_END = { HALLOWEEN15: Date.UTC(2026, 9, 31, 22, 59, 59) };
export const promoOf = (code) => { const c = String(code || "").trim().toUpperCase(); if (PROMO_END[c] && Date.now() >= PROMO_END[c]) return null; return PROMOS[c] ? { code: c, rate: PROMOS[c] } : null; };

/* Codes réservés à une PREMIÈRE commande : refusés si l'e-mail, ou la même adresse de livraison,
   a déjà une commande payée (carte via Stripe, Bitcoin via BTCPay). */
export const FIRST_ORDER_ONLY = ["BIENVENUE10"];
export async function alreadyCustomer(cu) {
  const { STRIPE_SECRET_KEY, BTCPAY_URL, BTCPAY_STORE_ID, BTCPAY_API_KEY } = process.env;
  const q = (v) => String(v || "").replace(/'/g, "\\'");
  const hits = [];
  if (STRIPE_SECRET_KEY) {
    const queries = [`status:'succeeded' AND metadata['email']:'${q(cu.email)}'`];
    if (cu.phone && cu.phone.replace(/\D/g, "").length >= 9) queries.push(`status:'succeeded' AND metadata['phone']:'${q(cu.phone)}'`);
    if (cu.address && cu.postcode) queries.push(`status:'succeeded' AND metadata['address']:'${q(cu.address)}' AND metadata['postcode']:'${q(cu.postcode)}'`);
    for (const query of queries) {
      try {
        const r = await fetch("https://api.stripe.com/v1/payment_intents/search?limit=1&query=" + encodeURIComponent(query), { headers: { Authorization: "Bearer " + STRIPE_SECRET_KEY } });
        if (r.ok && ((await r.json()).data || []).length) hits.push("stripe");
      } catch (e) {}
    }
  }
  if (BTCPAY_URL && BTCPAY_STORE_ID && BTCPAY_API_KEY) {
    try {
      const u = BTCPAY_URL.replace(/\/+$/, "") + "/api/v1/stores/" + encodeURIComponent(BTCPAY_STORE_ID) + "/invoices?status=Settled&take=50&textSearch=" + encodeURIComponent(cu.email);
      const r = await fetch(u, { headers: { Authorization: "token " + BTCPAY_API_KEY } });
      if (r.ok) { const list = await r.json(); if ((Array.isArray(list) ? list : []).some((i) => String((i.metadata && i.metadata.buyerEmail) || "").toLowerCase() === cu.email)) hits.push("btc"); }
    } catch (e) {}
  }
  return hits.length > 0;
}
export const FIRST_ORDER_MSG = { FR: "Le code BIENVENUE10 est réservé à une première commande. Retirez-le pour continuer.", EN: "The BIENVENUE10 code is for a first order only. Remove it to continue." };

/* Remise de 5 % pour un paiement en Bitcoin (frais évités, paiement définitif). Pas de cumul avec un code promo : le code, toujours ≥ 5 %, s'applique seul. */
export const BTC_DISCOUNT = 0.05;

export function computeOrder(items, zone, promoCode, pay, signature) {
  const promo = promoOf(promoCode);
  const btcRate = pay === "btc" && !promo ? BTC_DISCOUNT : 0;
  if (!Array.isArray(items) || items.length === 0 || items.length > MAX_LINES) throw new Error("panier invalide");
  if (!Object.prototype.hasOwnProperty.call(ZONE_RATE, zone)) throw new Error("zone invalide");
  const lines = items.map((it0) => {
    const it = it0 && it0.id === "retatrutide" ? { ...it0, id: "glp3rt" } : it0;   // ancien identifiant (paniers ouverts avant le renommage)
    const id = String(it && it.id || ""), size = String(it && it.size || "");
    const qty = Number(it && it.qty);
    const unit = PRICES[id] && PRICES[id][size];
    if (typeof unit !== "number") throw new Error("produit inconnu : " + id + " " + size);
    if (!Number.isInteger(qty) || qty < 1 || qty > MAX_QTY) throw new Error("quantité invalide");
    const min = 1;   // mode gros : l'unité est le kit
    if (qty < min) throw new Error("minimum " + min + " flacons pour " + id + " " + size);
    const gross = lineTotalFor(id, size, unit, qty);
    const rate = promo ? promo.rate : btcRate;
    const total = rate ? round2(gross * (1 - rate)) : gross;
    return { id, size, qty, unit, discount: round2(1 - total / (unit * qty)), total, gross };
  });
  const subtotal = round2(lines.reduce((s, l) => s + l.total, 0));
  const eu = zone === "FR" || zone === "EU";
  let shipping = ZONE_RATE[zone];
  // Seuil de livraison offerte calculé AVANT le code promo : un code ne fait jamais perdre la livraison offerte.
  const grossSubtotal = round2(lines.reduce((s, l) => s + l.gross, 0));
  if (FREE_SHIP_MIN > 0 && eu && grossSubtotal >= FREE_SHIP_MIN) shipping = 0;
  else if (lines.every((l) => l.id === "bac-water") && zone === "FR") shipping = BAC_ONLY_FR;
  const sig = signature === true;
  if (sig) shipping = round2(shipping + secureFee(zone, grossSubtotal));
  return { lines, subtotal, shipping, total: round2(subtotal + shipping), promo, btcRate, signature: sig, secureNote: sig ? secureNote(zone, grossSubtotal) : "" };
}

export default async function handler(req, res) {
  if (req.method !== "POST") { res.setHeader("Allow", "POST"); return res.status(405).json({ error: "méthode non autorisée" }); }
  const { BTCPAY_URL, BTCPAY_STORE_ID, BTCPAY_API_KEY, SITE_URL } = process.env;
  if (!BTCPAY_URL || !BTCPAY_STORE_ID || !BTCPAY_API_KEY) return res.status(503).json({ error: "paiement non configuré" });

  let body = req.body;
  if (typeof body === "string") { try { body = JSON.parse(body); } catch (e) { body = {}; } }
  const lang = body && body.lang === "EN" ? "EN" : "FR";

  let order;
  try { order = computeOrder(body && body.items, body && body.zone, body && body.promo, "btc", body && body.signature === true); }
  catch (e) { return res.status(400).json({ error: e.message }); }

  // Client : email + adresse de livraison, transmis à BTCPay (emails automatiques + expédition)
  const clean = (v, max) => String(v == null ? "" : v).replace(/[\r\n\t]+/g, " ").replace(/\s+/g, " ").trim().slice(0, max);
  const c = (body && body.customer) || {};
  const cu = {
    firstName: clean(c.firstName, 60), lastName: clean(c.lastName, 60), email: clean(c.email, 120).toLowerCase(),
    address: clean(c.address, 160), postcode: clean(c.postcode, 16), city: clean(c.city, 80), country: clean(c.country, 60), phone: clean(c.phone, 30),
  };
  if (!cu.firstName || !cu.lastName || !cu.address || !cu.postcode || !cu.city) return res.status(400).json({ error: "adresse incomplète" });
  if (!/^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]{2,}$/.test(cu.email)) return res.status(400).json({ error: "email invalide" });

  if (order.promo && FIRST_ORDER_ONLY.includes(order.promo.code) && await alreadyCustomer(cu)) return res.status(409).json({ error: FIRST_ORDER_MSG[lang === "FR" ? "FR" : "EN"] });

  // Stock du lot analysé : on refuse de vendre plus de flacons qu'il n'en reste.
  const { checkStock } = await import("./stock.mjs");
  const short = await checkStock(order.lines, lang).catch(() => null);
  if (short) return res.status(409).json({ error: short });

  const orderId = "NVX-" + Math.random().toString(36).slice(2, 8).toUpperCase();
  const site = (SITE_URL || "https://novalyxresearch.com").trim().replace(/[\/.\s]+$/, ""); // retire un « / » ou un « . » final : https://site.com. casse le retour après paiement
  const names = {};
  (Array.isArray(body.items) ? body.items : []).forEach((it) => { if (it && it.id) names[it.id + "|" + it.size] = clean(it.name, 60); });
  const desc = order.lines.map((l) => l.id + " " + l.size + " x" + l.qty).join(", ");

  try {
    const r = await fetch(BTCPAY_URL.replace(/\/+$/, "") + "/api/v1/stores/" + encodeURIComponent(BTCPAY_STORE_ID) + "/invoices", {
      method: "POST",
      headers: { "Content-Type": "application/json", Authorization: "token " + BTCPAY_API_KEY },
      body: JSON.stringify({
        amount: order.total.toFixed(2),
        currency: "EUR",
        metadata: {
          orderId,
          buyerName: cu.firstName + " " + cu.lastName,
          buyerEmail: cu.email,
          buyerAddress1: cu.address,
          buyerZip: cu.postcode,
          buyerCity: cu.city,
          buyerCountry: cu.country,
          buyerPhone: cu.phone || undefined,
          itemDesc: "Novalyx Research — " + orderId,
          zone: body.zone,
          acks: body.acks ? "18+ pro recherche-seule CGV " + new Date().toISOString() : undefined,
          lines: order.lines.map((l) => ({ ...l, label: (names[l.id + "|" + l.size] || l.id) + " " + l.size + " × 10 (kit) × " + l.qty })),
          lang: String((body && body.lang) || "FR"),
          subtotal: order.subtotal,
          shipping: order.shipping,
          signature: order.secureNote || undefined,
          summary: desc.slice(0, 500),
          promo: order.promo ? order.promo.code : (order.btcRate ? "BITCOIN-5" : undefined),
          source: clean(body.source, 200) || undefined,
          news: body && body.news === true ? "1" : undefined,
        },
        checkout: {
          expirationMinutes: 60,
          paymentTolerance: 2,
          redirectURL: site + "/?paid=" + orderId,
          redirectAutomatically: true,
          defaultLanguage: lang === "FR" ? "fr-FR" : "en",
        },
      }),
    });
    const data = await r.json().catch(() => ({}));
    if (!r.ok || !data.checkoutLink) return res.status(502).json({ error: "facture non créée" });
    return res.status(200).json({ url: data.checkoutLink, orderId, total: order.total });
  } catch (e) {
    return res.status(502).json({ error: "serveur de paiement injoignable" });
  }
}
