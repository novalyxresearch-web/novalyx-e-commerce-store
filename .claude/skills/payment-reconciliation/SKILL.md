---
name: payment-reconciliation
description: Use when checking that every Novalyx, Aqualyx or Glykéa order was really paid and shipped, and every payment matches an order: Stripe Checkout sessions and payouts, BTCPay invoices (Settled), bank transfers (virement) when enabled, refunds, disputes, fees, money that should have reached the bank. Weekly and monthly matching routine readable on a phone, gaps to chase, gross amounts for the livre des recettes and URSSAF. Not invoice wording (invoices-bookkeeping) nor cash planning (cash-flow-forecasting).
---

<!-- Adapted from "payment-reconciliation-automation" in finsilabs/awesome-ecommerce-skills
     (MIT licence, https://github.com/finsilabs/awesome-ecommerce-skills).
     Rewritten for a French micro-entrepreneur with a custom React/Vite shop on Vercel taking Stripe Checkout,
     BTCPay and occasional bank transfers. A2X/Synder/QuickBooks/Xero/PayPal/Slack parts removed;
     standalone, no reference files, no installs, no code to deploy. -->

# Rapprochement des paiements (Novalyx, Aqualyx, Glykéa)

Trois questions, chaque semaine :
1. **Chaque commande payée a-t-elle été expédiée ?** (sinon : client oublié, litige assuré)
2. **Chaque colis parti a-t-il été payé ?** (sinon : produit offert sans le savoir)
3. **L'argent annoncé est-il arrivé sur le compte bancaire ?** (sinon : virement Stripe bloqué, retenue, remboursement oublié)

## 1. Ce qu'il faut savoir sur la boutique (vérifier dans le code avant de conseiller)

- Chaque commande a un identifiant **`orderId`** (ex. `NVX-AB12CD`), créé dans `api/checkout.mjs` / `api/card.mjs` et stocké dans les **métadonnées** de la session Stripe Checkout ou de la facture BTCPay. C'est la clé pour tout rapprocher.
- **Carte** : `api/notify.mjs` relit chez Stripe chaque session `checkout.session.completed` réellement payée et envoie l'e-mail de commande au vendeur. Une commande sans e-mail reçu peut exister quand même : la source de vérité est le tableau de bord Stripe, pas la boîte mail.
- **Bitcoin** : seules les factures BTCPay **Settled** (réglées) comptent comme payées. « Processing » = en attente de confirmation ; « Expired » ou « Invalid » = pas payé, ne pas expédier. Une facture payée en retard ou en partie doit être traitée à la main.
- **Virement** : `CONFIG.TRANSFER_ON` dans `src/App.jsx` (désactivé à ce jour). S'il revient, une commande par virement n'est payée **que quand le montant est crédité** sur le compte, avec la bonne référence ; les ventes payées par virement se retirent du stock à la main (`MANUAL_SOLD` dans `api/stock.mjs`).
- Le fondateur n'a qu'un téléphone : tout se fait depuis les applis Stripe, BTCPay (navigateur), la banque, et un tableau simple (Sheets ou notes). Si un connecteur Stripe est disponible dans la session, l'utiliser **en lecture seule** pour lister sessions, remboursements, litiges et virements.

## 2. La routine hebdomadaire (15 minutes)

Prendre la semaine écoulée (lundi → dimanche, en rapprochant J-1 et pas le jour même : les paiements de la veille peuvent encore être en cours).

1. **Lister les paiements** :
   - Stripe → Paiements réussis de la semaine (montant, date, `orderId` en métadonnée).
   - BTCPay → Factures Settled de la semaine (montant en euros facturé, `orderId`).
   - Banque → virements clients reçus (si le virement est actif).
2. **Lister les envois** : numéros de suivi Colissimo envoyés aux clients (réponses aux e-mails de commande, ou le tableau d'expédition de `shipping-tracking`).
3. **Faire correspondre** ligne à ligne par `orderId`, montant et nom. Classer chaque écart :

| Écart | Ce que ça veut dire | Action |
|---|---|---|
| Payé, pas expédié | Commande oubliée ou e-mail non reçu | Expédier aujourd'hui ou écrire au client ; vérifier pourquoi l'e-mail n'est pas arrivé (`shop-monitoring`) |
| Expédié, pas trouvé dans les paiements | Facture BTCPay non Settled, virement jamais crédité, erreur de saisie | Retrouver la preuve de paiement ; sinon contacter le client poliment, sans accuser |
| Montant différent | Code promo, remise Bitcoin −5 %, option livraison sécurisée, paiement BTC partiel | Recalculer avec les règles de `computeOrder` ; un vrai trou = à signaler |
| Remboursé chez Stripe/BTCPay | Retour, annulation, rétractation | Vérifier que le stock et le livre des recettes sont corrigés, et qu'un avoir est fait si une facture existait (`invoices-bookkeeping`) |
| Litige / chargeback | Contestation carte | Répondre dans le délai Stripe avec preuves (`fraud-chargebacks`) |

4. Écrire le résultat en 3 lignes : « X commandes, Y € encaissés, Z écarts (détail) ».

## 3. La routine mensuelle (30 minutes)

1. **Stripe → Virements (payouts)** : chaque virement Stripe vers la banque doit apparaître sur le relevé, au centime près. Montant du virement = paiements − frais Stripe − remboursements − litiges (± réserve éventuelle). Un virement en retard ou suspendu = alerte immédiate (risque de compte bloqué, voir `cash-flow-forecasting`).
2. **BTCPay** : noter, pour chaque facture Settled, le montant **en euros facturé au client**. Si les bitcoins sont gardés puis convertis plus tard, l'écart de change n'est pas une vente : le signaler au comptable plutôt que de le traiter soi-même.
3. **Frais** : total des frais Stripe du mois ÷ total encaissé par carte. Si le taux s'écarte nettement du tarif Stripe attendu, chercher pourquoi (cartes hors UE, conversion de devise, litiges).
4. **Livre des recettes** : en micro-entreprise, on déclare à l'URSSAF le **chiffre d'affaires encaissé brut**, c'est-à-dire ce que le client a payé, **sans déduire** les frais Stripe ni les frais de port payés à La Poste. Un remboursement réduit les recettes du mois où il est fait. Le détail des mentions et de la conservation est dans `invoices-bookkeeping`.
5. **Écarts de plus de 30 jours** non résolus : les lister au fondateur ; ne jamais les « effacer » sans explication.

## 4. Règles

- Ne jamais marquer une commande comme payée sur une capture d'écran envoyée par le client : seuls Stripe, BTCPay (Settled) ou le relevé bancaire font foi.
- Ne jamais résoudre un écart automatiquement : chaque correction a une raison écrite (date, montant, cause).
- Ne pas recopier de numéros de carte, IBAN complets ou données de paiement dans un tableau, un e-mail ou un message : l'`orderId`, le montant et le nom suffisent (`rgpd-shop`).
- Garder les exports mensuels (Stripe, BTCPay, relevés) : ce sont des pièces comptables à conserver 10 ans.
- Pas de logiciel payant de rapprochement à ce volume ; le proposer seulement au-delà de quelques centaines de paiements par mois.

## 5. Ce que tu rends au fondateur

Un résumé lisible sur téléphone : commandes, encaissé (carte / Bitcoin / virement), remboursements, frais, virements reçus en banque, puis **la liste des écarts avec l'action proposée pour chacun**. Rien n'est remboursé, annulé ou modifié sans son accord.
