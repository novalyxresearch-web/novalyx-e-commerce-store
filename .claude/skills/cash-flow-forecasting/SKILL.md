---
name: cash-flow-forecasting
description: Use when the founder asks whether there is enough cash for a supplier order, an ad budget or a slow month, how long the money lasts (runway), when Stripe, BTCPay or bank-transfer money really lands, or wants a 13-week cash plan for Novalyx, Aqualyx and Glykéa: weekly in/out model, supplier deposits and overseas lead times, URSSAF and tax dates, refunds and disputes, base/bear/bull scenarios, Stripe hold risk.
---

<!-- Adapted from "cash-flow-forecasting" in finsilabs/awesome-ecommerce-skills (MIT licence, https://github.com/finsilabs/awesome-ecommerce-skills).
     Rewritten for a solo French founder (micro-entreprise or small company) selling on a custom React/Vite shop on Vercel,
     paid by Stripe, BTCPay (Bitcoin) and bank transfer. Shopify/WooCommerce/Amazon/US payroll parts and paid cash-flow apps removed.
     Standalone, no reference files, no installs. Not accounting or tax advice: dates and rates are to be confirmed with the accountant or on urssaf.fr / impots.gouv.fr. -->

# Prévision de trésorerie (Novalyx, Aqualyx, Glykéa)

La trésorerie, c'est **quand l'argent arrive vraiment sur le compte et quand il en sort**, pas le chiffre d'affaires. Pour un petit e-commerce qui achète en Chine ou ailleurs, l'écart est énorme : on paie le fournisseur des semaines avant de vendre, Stripe garde l'argent quelques jours, un remboursement part avant que le flacon revienne.

Objectif de cette compétence : un **plan sur 13 semaines**, mis à jour chaque lundi en 10 minutes depuis le téléphone, qui répond à trois questions :
1. Est-ce que je peux payer cette commande fournisseur / ce budget pub sans tomber sous mon plancher ?
2. Combien de semaines je tiens si les ventes baissent de 30 % ?
3. Quelle semaine sera la plus serrée, et pourquoi ?

## 1. Rassembler les chiffres (3 derniers mois minimum, 12 si possible)

| Source | Où la trouver | Ce qu'on en tire |
|---|---|---|
| Ventes carte | Stripe → Paiements (export CSV) | Montant et date de chaque vente, remboursements, litiges |
| Versements Stripe | Stripe → Soldes → Virements | **Date réelle** d'arrivée sur la banque et délai habituel ; réserve éventuelle |
| Ventes Bitcoin | BTCPay → Factures (Settled uniquement) | Montant en € au moment du paiement |
| Conversion BTC → € | Relevés Revolut / Kraken / Coinbase | Délai et coût réel de conversion ; écart de cours |
| Virements clients | Relevé bancaire | Arrivée réelle (la commande part seulement une fois le virement crédité) |
| Achats et frais | Relevé bancaire + factures fournisseurs | Fournisseurs, transport, douane, Colissimo, emballages, pubs, abonnements |
| Commandes reçues par e-mail | Boîte de réception (e-mails de `api/notify.mjs`) | Nombre de commandes par semaine, panier moyen |

Ne pas reprendre les prix depuis la mémoire : prix et frais de port sont dans `src/App.jsx` et `api/checkout.mjs`.

## 2. Délai d'encaissement par moyen de paiement

| Moyen | Délai typique (à vérifier sur ses propres relevés) | Points d'attention |
|---|---|---|
| Carte (Stripe Checkout / liens de paiement) | Quelques jours ouvrés, selon le calendrier de versement réglé dans Stripe | Premier versement souvent plus long ; Stripe peut instaurer une **réserve** ou suspendre les versements (risque élevé pour un vendeur de peptides de recherche) |
| Bitcoin (BTCPay) | Immédiat dans le portefeuille, puis délai de conversion | Le cours bouge : prévoir l'arrivée en € avec une décote, ou convertir dès réception |
| Virement bancaire | Le jour où il est crédité | Pas de délai après crédit, mais client lent à payer = commande en attente |
| Pro / B2B à 30 jours | 30 jours après facture, souvent plus | Voir la compétence `b2b-wholesale` ; compter quelques retards |

Règle : chaque vente prévue est placée dans la colonne de la **semaine où l'argent arrive**, pas celle de la commande.

## 3. Le tableau sur 13 semaines

Une colonne par semaine, une ligne par poste. À faire dans un tableau (Sheets, ou tableur du téléphone) :

```
                                    S1    S2    S3   ...  S13
TRÉSORERIE DE DÉBUT DE SEMAINE

ENTRÉES
  + Versements Stripe (ventes carte des jours précédents)
  + Bitcoin converti en €
  + Virements clients
  + Paiements pros (factures échues cette semaine)

SORTIES
  - Fournisseurs : acompte à la commande / solde avant expédition
  - Transport international, dédouanement, TVA à l'import si applicable
  - Colissimo et emballages (≈ nombre de colis prévus × coût unitaire)
  - Publicité (date de prélèvement, pas date de diffusion)
  - Abonnements : hébergement, domaine, e-mail, outils
  - Remboursements (rétractation, produit non conforme) et litiges carte
  - Cotisations URSSAF (déclaration mensuelle ou trimestrielle du CA encaissé)
  - Impôt (versement libératoire si choisi), CFE (en fin d'année), TVA si redevable
  - Rémunération que le fondateur se verse

VARIATION DE LA SEMAINE
TRÉSORERIE DE FIN DE SEMAINE
PLANCHER (alerte si la fin de semaine passe dessous)
```

Conseils de remplissage :
- **Fournisseurs** : noter pour chaque commande la date de l'acompte, la date du solde et la date d'arrivée prévue du stock. Le stock commandé en S2 ne se vend souvent qu'en S8 ou S9 : c'est là que la trésorerie se creuse. Relier à `demand-forecasting` pour les quantités.
- **URSSAF / impôts** : les échéances sont connues à l'avance. Les inscrire dès maintenant sur les 13 semaines. Les taux exacts dépendent du statut et de l'activité : les vérifier sur urssaf.fr ou auprès du comptable, ne pas les inventer.
- **TVA** : tant que la franchise en base s'applique, pas de TVA à reverser. Si les seuils approchent, voir `vat-eu-sales` et prévoir la ligne.
- **Remboursements** : réserver chaque semaine un petit pourcentage des ventes, basé sur l'historique réel. Le remboursement part souvent avant le retour du produit.
- **Litiges carte** : en plus du montant repris, Stripe facture des frais par litige (voir sa grille). Voir `fraud-chargebacks`.

## 4. Plancher de trésorerie

Fixer un montant sous lequel on ne descend jamais : au minimum **4 à 6 semaines de charges fixes** (abonnements, URSSAF, rémunération du fondateur), plus le coût d'un réassort urgent du produit le plus vendu. Toute décision (commande, pub) qui fait passer une semaine sous le plancher est reportée, réduite ou financée autrement.

## 5. Trois scénarios, toujours

| Scénario | Hypothèse | Sert à |
|---|---|---|
| Base | Moyenne des 4 dernières semaines | Décider au quotidien |
| Bas | 70 % des ventes de la base | Savoir combien de semaines on tient |
| Haut | 125 % de la base | Vérifier qu'on peut financer le réassort si ça marche |

Règle d'or : en scénario bas, **seuls les coûts variables baissent** (colis, emballages, pubs si on les coupe). Les charges fixes et les commandes fournisseurs déjà passées restent.

Scénario spécial **« Stripe bloqué »** (surtout pour Novalyx) : les versements carte s'arrêtent pendant 4 à 8 semaines et une partie est retenue. Combien de semaines tient-on avec le Bitcoin et les virements seuls ? Si la réponse est « moins de 4 », garder plus de réserve et pousser les autres moyens de paiement, honnêtement (avantage réel, pas de fausse urgence).

**Autonomie (runway)** = nombre de semaines avant que le scénario bas passe sous le plancher.

## 6. La routine du lundi (10 minutes)

1. Remplacer la semaine écoulée par les vrais chiffres du relevé bancaire.
2. Comparer la trésorerie de fin réelle avec la prévision. Écart de plus de 10 % : en trouver la cause avant de continuer.
3. Ajouter une nouvelle semaine 13.
4. Regarder la semaine la plus basse des trois scénarios.
5. Une seule décision : commander / attendre / réduire la pub / relancer un pro qui doit de l'argent.

## 7. Erreurs fréquentes

| Erreur | Correction |
|---|---|
| Confondre ventes et argent encaissé | Placer chaque vente à la date du versement réel |
| Oublier que le stock se paie avant de se vendre | Inscrire acompte et solde fournisseur à leurs dates, et la vente du lot 6 à 10 semaines plus tard |
| Pub comptée à la date de diffusion | Utiliser la date de prélèvement sur la carte |
| Oublier URSSAF, CFE, impôt | Les inscrire en début de trimestre, ce sont des dates connues |
| Bitcoin compté au cours du jour de la vente | Appliquer une décote ou convertir à réception |
| Un seul scénario | Toujours base + bas, et « Stripe bloqué » pour Novalyx |
| Dépenser l'argent des précommandes | Le garder de côté jusqu'à l'expédition : il faudra peut-être rembourser |

## 8. Garde-fous

- Ce n'est ni de la comptabilité ni du conseil fiscal : confirmer taux et échéances avec le comptable ou les sites officiels.
- Ne jamais promettre une date de livraison ou une précommande pour « faire rentrer de la trésorerie » si le stock n'est pas sûr d'arriver à temps.
- Les fichiers d'export contiennent des données clients : les garder privés, ne pas les partager, supprimer les colonnes inutiles (voir `rgpd-shop`).

Compétences liées : `profit-margin-analysis`, `demand-forecasting`, `vat-eu-sales`, `b2b-wholesale`, `fraud-chargebacks`, `pricing`.
