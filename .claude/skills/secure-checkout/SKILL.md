---
name: secure-checkout
description: Use when hardening or auditing the security of the Novalyx, Aqualyx or Glykéa shops (React/Vite + /api functions on Vercel) around payment: HTTP security headers in vercel.json (HSTS, CSP, frame, referrer), which third-party scripts may load, keeping card data on Stripe's side, secrets that must never use the VITE_ prefix, webhook signatures, 2FA on GitHub/Vercel/Stripe/BTCPay/domain/email, npm dependency checks, or after a security scan flags missing headers.
---

<!-- Adapted from "secure-checkout" in finsilabs/awesome-ecommerce-skills (MIT licence, https://github.com/finsilabs/awesome-ecommerce-skills).
     Rewritten for a custom React/Vite storefront on Vercel paying through Stripe Checkout / Payment Links (redirect), BTCPay and bank transfer.
     Shopify/WooCommerce/BigCommerce/Next.js middleware parts removed. Standalone, no reference files, no installs. -->

# Paiement sécurisé (boutiques sur Vercel)

Le risque n°1 d'une boutique : un script malveillant injecté dans la page qui vole des données ou remplace un lien de paiement (attaque type « Magecart »), ou un compte (GitHub, Vercel, Stripe, e-mail) piraté. Cette compétence sert à vérifier et durcir la boutique **sans casser le paiement**.

## 1. Comment la boutique paie aujourd'hui (à revérifier dans le code)

- Carte : redirection vers **Stripe** (liens `https://buy.stripe.com/...` dans `src/App.jsx`, et sessions Stripe Checkout créées par `api/card.mjs`). Le numéro de carte est saisi **chez Stripe**, jamais sur le site. C'est le niveau le plus simple de conformité PCI (questionnaire SAQ A). **Garder ce modèle** : ne jamais ajouter un champ carte sur le site.
- Bitcoin : facture BTCPay ; `api/btcpay.mjs` vérifie la signature HMAC (`BTCPay-Sig`) avant d'agir.
- Virement : RIB affiché, commande expédiée une fois le virement crédité.
- Scripts tiers chargés : statistiques Vercel (`/_vercel/insights/script.js`), Metricool (`tracker.metricool.com`, chargé après accord cookies), polices Google (`fonts.googleapis.com` / `fonts.gstatic.com`). Toute nouvelle balise doit être ajoutée à la liste ci-dessous **et** à la politique de cookies (`rgpd-shop`).

Avant de conseiller quoi que ce soit, relancer : `grep -oE 'https://[a-z0-9.-]+' src/App.jsx index.html | sort -u` et lire `vercel.json`.

## 2. En-têtes de sécurité dans vercel.json

Vercel sert le site en HTTPS automatiquement. Les en-têtes s'ajoutent avec une clé `headers` dans `vercel.json`, **à côté** de `rewrites` et `crons` (ne rien supprimer de l'existant) :

```json
"headers": [
  {
    "source": "/(.*)",
    "headers": [
      { "key": "Strict-Transport-Security", "value": "max-age=63072000; includeSubDomains" },
      { "key": "X-Content-Type-Options", "value": "nosniff" },
      { "key": "X-Frame-Options", "value": "DENY" },
      { "key": "Referrer-Policy", "value": "strict-origin-when-cross-origin" },
      { "key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=(), payment=()" }
    ]
  },
  {
    "source": "/api/(.*)",
    "headers": [ { "key": "Cache-Control", "value": "no-store" } ]
  }
]
```

- `includeSubDomains` : vérifier d'abord que **tous** les sous-domaines (ex. une boutique BTCPay sur un sous-domaine) sont en HTTPS. Ne pas ajouter `preload` sans en comprendre les conséquences (difficile à retirer).
- `X-Frame-Options: DENY` empêche d'afficher la boutique dans une iframe (anti-clickjacking). Sans effet sur la redirection vers Stripe.

## 3. Content-Security-Policy (CSP) : en deux temps

La CSP dit au navigateur quels scripts ont le droit de tourner. Mal réglée, elle **casse le site**. Procédure :

1. Commencer par l'en-tête **`Content-Security-Policy-Report-Only`** (n'empêche rien, signale seulement dans la console).
2. Ouvrir le site sur téléphone et ordinateur, parcourir accueil → produit → panier → paiement carte, BTC, virement, accepter et refuser les cookies. Relever toutes les violations dans la console (ou via `webapp-testing`).
3. Corriger la liste, puis seulement passer à `Content-Security-Policy`.

Point de départ pour cette boutique (à ajuster après l'étape 2) :

```
default-src 'self';
script-src 'self' https://tracker.metricool.com 'sha256-<empreinte du petit script inline de index.html>';
style-src 'self' 'unsafe-inline' https://fonts.googleapis.com;
font-src 'self' https://fonts.gstatic.com;
img-src 'self' data: https:;
connect-src 'self' https://*.metricool.com;
frame-ancestors 'none';
form-action 'self' https://checkout.stripe.com https://buy.stripe.com;
base-uri 'self';
object-src 'none';
upgrade-insecure-requests
```

- `index.html` contient un script inline (`window.va = ...`) : soit le déplacer dans un fichier, soit autoriser son empreinte `sha256-...` (calculée sur son contenu exact). **Ne jamais** mettre `'unsafe-inline'` dans `script-src` : cela annule la protection.
- `'unsafe-inline'` dans `style-src` est un compromis accepté ici, car React met des styles dans les attributs `style`. Ce sont les scripts qui comptent.
- Les liens vers Stripe, BTCPay ou janoshik.com sont des **navigations**, pas des scripts : ils n'ont pas besoin d'être dans `script-src`.
- Ajouter un outil (pixel Meta/TikTok, chat, avis) = l'ajouter à la CSP **et** au bandeau cookies avant la mise en ligne. Jamais de widget de chat ou de pixel sur une page qui affiche des données de paiement ou de commande.

## 4. Secrets et clés

- Les variables d'environnement Vercel qui commencent par **`VITE_` sont copiées dans le code envoyé au navigateur**. Une clé secrète Stripe (`sk_...`), un mot de passe SMTP, un secret de webhook ne doivent **jamais** porter ce préfixe. Vérifier : `grep -rn "VITE_" src/ vite.config.js` et `grep -rnE "sk_(live|test)_|whsec_" src/ public/ index.html` (doit être vide).
- Les secrets vivent uniquement dans Vercel → Settings → Environment Variables et sont lus dans `api/*.mjs` via `process.env`.
- Ne jamais coller une clé dans un commit, une issue GitHub ou un message. Si c'est arrivé : la **révoquer et en créer une nouvelle** chez le fournisseur (supprimer le commit ne suffit pas).
- Webhooks : toujours vérifier la signature (déjà fait pour BTCPay) et refuser sans elle. Pour un futur webhook Stripe, vérifier l'en-tête `Stripe-Signature` avec le secret `whsec_`.
- Le montant facturé est **recalculé côté serveur** (`api/checkout.mjs`, `computeOrder`) : ne jamais faire confiance à un prix envoyé par le navigateur.

## 5. Comptes : la vraie porte d'entrée

Un compte piraté permet de modifier les liens de paiement ou le code. Pour chacun : **double authentification (2FA)** par application ou clé, pas par SMS si possible, et codes de secours rangés hors du téléphone.

- GitHub (le code), Vercel (le déploiement et les secrets), Stripe, BTCPay / portefeuille, registrar du domaine (DNS), boîte e-mail de la boutique (récupération de tous les autres comptes), Revolut / Kraken / Coinbase.
- Retirer les accès des personnes ou applications qui n'en ont plus besoin (GitHub → Settings → Applications ; Vercel → Team ; Stripe → Équipe et clés API).
- Activer les alertes de connexion quand le service le propose.

## 6. Dépendances

- `npm audit --omit=dev` après chaque ajout de paquet ; corriger les failles « high/critical » qui touchent le code envoyé au navigateur ou `api/`.
- Activer les alertes Dependabot sur le dépôt GitHub (Settings → Code security), sans fusion automatique.
- Moins de paquets = moins de risques : ne pas ajouter une librairie pour une fonction de 10 lignes.

## 7. Vérification après chaque changement de sécurité

1. Paiement carte, BTC et virement testés de bout en bout (mode test Stripe, jamais de vrai paiement pour tester).
2. Console du navigateur : aucune erreur CSP sur les pages panier et paiement.
3. En-têtes visibles : `curl -sI https://novalyxresearch.com | grep -iE 'strict|content-security|frame|referrer|nosniff'`.
4. Bandeau cookies : refuser → aucun appel vers Metricool dans l'onglet réseau.
5. En cas de doute, revenir en arrière tout de suite (Vercel → Deployments → version précédente → Promote).

## 8. Erreurs fréquentes

| Problème | Solution |
|---|---|
| CSP passée directement en mode bloquant, site cassé | Toujours commencer en `Report-Only` |
| `'unsafe-inline'` ajouté aux scripts pour « réparer » | Empreinte `sha256` ou script déplacé dans un fichier |
| Clé secrète dans une variable `VITE_` | La renommer, la révoquer chez le fournisseur, en recréer une |
| Pixel ajouté sans mise à jour du bandeau et de la CSP | Ajouter les trois en même temps, ou rien |
| 2FA par SMS sur l'e-mail de la boutique | Passer à une application d'authentification |

Ne jamais modifier le site de sa propre initiative : décrire le changement proposé (fichier, avant/après) et attendre l'accord du fondateur.

Compétences liées : `bot-protection`, `fraud-chargebacks`, `rgpd-shop`, `webapp-testing`, `checkout-optimization`.
