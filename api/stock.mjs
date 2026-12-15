/* ═══════════════════════════════════════════════════════════
   Novalyx Research — stock en temps réel du lot analysé
   Fonction serveur Vercel : /api/stock   →   { left: { glp3rt: 17 }, ... }

   Stock affiché = stock de départ − flacons PAYÉS depuis la date de départ :
     • carte bancaire : sessions Stripe Checkout terminées et payées (métadonnée « items ») ;
     • Bitcoin : factures BTCPay « Settled » ou « Processing » (métadonnée « lines »).
   Les virements bancaires ne sont pas payés au moment de la commande :
   ils se retirent à la main avec MANUAL_SOLD ci-dessous.

   Pour un NOUVEAU lot : changer START_STOCK et START_DATE DU PRODUIT concerné (et remettre son MANUAL_SOLD à 0).

   Variables d'environnement utilisées (déjà présentes) : STRIPE_SECRET_KEY, BTCPAY_URL, BTCPAY_STORE_ID, BTCPAY_API_KEY.
   Facultatif : BTCPAY_READ_KEY, une clé BTCPay avec la permission « voir les factures »,
   si la clé principale ne peut que créer des factures.
═══════════════════════════════════════════════════════════ */

export const START_STOCK = { glp3rt: 10, "bac-water": 1 };   // en KITS de 10 flacons (mode gros) — GLP-3RT : lot NLR-2026-002
// Ventes comptées à partir de ce moment, PAR PRODUIT (chaque produit a son propre lot).
export const START_DATE = { glp3rt: "2026-12-15T11:46:00Z", "bac-water": "2026-11-08T19:00:00Z" };
export const MANUAL_SOLD = { glp3rt: 0, "bac-water": 0 };               // virements payés, ventes hors site…
// Formats qui puisent dans le stock, et combien de flacons chacun retire.
const UNITS = { glp3rt: { "5mg": 1 }, "bac-water": { "3ml vial": 1 } };   // 1 unité = 1 kit de 10 flacons

// Le Kit GLP-3RT retire aussi des flacons de GLP-3RT du stock (garder identique à KIT_UNITS dans src/App.jsx).
const KIT_UNITS = {};
const toUnix = (d) => Math.floor(Date.parse(d) / 1000);
const startOf = (id) => toUnix(START_DATE[id]);
// `t` = date de la commande (secondes) : une vente compte seulement pour le lot en cours du produit.
const addSold = (sold, l, t) => {
  if (UNITS[l.id] && t >= startOf(l.id)) sold[l.id] = (sold[l.id] || 0) + unitsOf(l.id, l.size, l.qty);
  if (KIT_UNITS[l.id] && t >= startOf("glp3rt")) sold.glp3rt = (sold.glp3rt || 0) + (KIT_UNITS[l.id][l.size] || 0) * (Number(l.qty) || 0);
};

const startUnix = () => Math.min(...Object.values(START_DATE).map(toUnix));
const unitsOf = (id, size, qty) => (UNITS[id] && UNITS[id][size] ? UNITS[id][size] * (Number(qty) || 0) : 0);

/* Format compact écrit par /api/card : "glp3rt|5mg|2;bac-water|3ml vial|2" */
export const encodeItems = (lines) => lines.map((l) => [l.id, l.size, l.qty].join("|")).join(";").slice(0, 490);
const decodeItems = (s) => String(s || "").split(";").filter(Boolean).map((x) => { const [id, size, qty] = x.split("|"); return { id: id === "retatrutide" ? "glp3rt" : id, size, qty: Number(qty) }; });   // anciennes commandes

async function soldStripe(key, sold) {
  let after = null, pages = 0;
  do {
    const q = new URLSearchParams({ limit: "100", status: "complete", "created[gte]": String(startUnix()) });
    if (after) q.set("starting_after", after);
    const r = await fetch("https://api.stripe.com/v1/checkout/sessions?" + q, { headers: { Authorization: "Bearer " + key }, signal: AbortSignal.timeout(4000) });
    if (!r.ok) throw new Error("stripe " + r.status);
    const d = await r.json();
    for (const s of d.data || []) {
      if (s.payment_status !== "paid") continue;
      for (const l of decodeItems(s.metadata && s.metadata.items)) addSold(sold, l, s.created || 0);
    }
    after = d.has_more && d.data.length ? d.data[d.data.length - 1].id : null;
  } while (after && ++pages < 20);
}

async function soldBtc(env, sold) {
  const key = env.BTCPAY_READ_KEY || env.BTCPAY_API_KEY;
  if (!env.BTCPAY_URL || !env.BTCPAY_STORE_ID || !key) return;
  const base = env.BTCPAY_URL.replace(/\/+$/, "") + "/api/v1/stores/" + encodeURIComponent(env.BTCPAY_STORE_ID) + "/invoices";
  const q = "?status=Settled&status=Processing&take=500&startDate=" + startUnix();
  const r = await fetch(base + q, { headers: { Authorization: "token " + key }, signal: AbortSignal.timeout(4000) });   // limite de temps : un serveur BTCPay qui ne répond pas ne doit pas bloquer les paiements
  if (!r.ok) throw new Error("btcpay " + r.status);
  const list = await r.json();
  for (const inv of Array.isArray(list) ? list : []) {
    const lines = inv.metadata && Array.isArray(inv.metadata.lines) ? inv.metadata.lines : [];
    const t = Number(inv.createdTime) || 0;
    for (const l of lines) if (l) addSold(sold, l, t);
  }
}

/* Stock restant, par produit. `ok` = false si une source n'a pas pu être lue (on affiche quand même). */
export async function getStock(env = process.env) {
  const sold = {}, errors = [];
  if (env.STRIPE_SECRET_KEY) { try { await soldStripe(env.STRIPE_SECRET_KEY, sold); } catch (e) { errors.push(String(e.message)); } }
  try { await soldBtc(env, sold); } catch (e) { errors.push(String(e.message)); }
  const left = {};
  for (const id of Object.keys(START_STOCK)) left[id] = Math.max(0, START_STOCK[id] - (sold[id] || 0) - (MANUAL_SOLD[id] || 0));
  return { left, sold, ok: errors.length === 0, errors };
}

/* Précommandes ouvertes (id → formats). Vide = seuls les produits EN STOCK sont commandables. Garder identique à PREORDER_OPEN dans src/App.jsx. */
export const PREORDER_OPEN = {};

/* Vérifie qu'un panier est commandable et ne dépasse pas le stock. Renvoie un message d'erreur, ou null si c'est bon. */
export async function checkStock(lines, lang = "FR") {
  const FR = lang === "FR";
  // Un produit sans stock et sans précommande ouverte est « à venir » : on refuse la commande.
  const closed = lines.filter((l) => !(PREORDER_OPEN[l.id] || []).includes(l.size));
  const needStock = closed.filter((l) => !(UNITS[l.id] && UNITS[l.id][l.size]));
  if (needStock.length) return FR ? "Ce produit n'est pas encore disponible à la commande (à venir)." : "This product is not yet available to order (coming soon).";
  const need = {};
  for (const l of lines) {
    if (UNITS[l.id] && UNITS[l.id][l.size]) need[l.id] = (need[l.id] || 0) + unitsOf(l.id, l.size, l.qty);
    if (KIT_UNITS[l.id] && KIT_UNITS[l.id][l.size]) need.glp3rt = (need.glp3rt || 0) + KIT_UNITS[l.id][l.size] * (Number(l.qty) || 0);
  }
  if (!Object.keys(need).length) return null;
  const { left } = await getStock();
  for (const id of Object.keys(need)) {
    // Stock à 0 sans précommande ouverte : refusé (voir plus haut) ; avec précommande ouverte : accepté.
    if (left[id] <= 0 && closed.some((l) => l.id === id)) return FR ? "Ce lot est épuisé : le prochain lot sera bientôt disponible." : "This batch is sold out: the next batch will be available soon.";
    if (left[id] > 0 && need[id] > left[id]) {
      return lang === "FR"
        ? `Il ne reste que ${left[id]} kit${left[id] > 1 ? "s" : ""} en stock. Réduisez la quantité.`
        : `Only ${left[id]} kit${left[id] > 1 ? "s" : ""} left in stock. Please reduce the quantity.`;
    }
  }
  return null;
}

export default async function handler(req, res) {
  const { left, ok } = await getStock();
  res.setHeader("Cache-Control", "public, s-maxage=30, stale-while-revalidate=60");
  return res.status(200).json({ left, ok });
}
