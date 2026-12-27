---
name: supplier-orders
description: Use when ordering from an existing supplier for Novalyx, Aqualyx or Glykéa (purchase order / bon de commande, proforma, deposit, Incoterm, delivery date), when a supplier shipment arrives (count, damage, lot numbers, analysis report or CE documents, quarantine before sale, stock update in api/stock.mjs), when a supplier is late, short or sends defects, or when comparing suppliers on delivery, fill and defect rates. Finding a new supplier is supplier-sourcing; how much to order is demand-forecasting.
---

<!-- Adapted from "vendor-management" in finsilabs/awesome-ecommerce-skills
     (MIT licence, https://github.com/finsilabs/awesome-ecommerce-skills).
     Rewritten for a solo French founder buying from overseas and EU suppliers, with a custom React/Vite shop on Vercel.
     QuickBooks/Cin7/ATUM/NetSuite/supplier-portal and database code removed; brand guardrails (RUO, medical-device
     documents for Glykéa) added; standalone, no reference files, no installs. -->

# Commandes fournisseurs & réception (Novalyx, Aqualyx, Glykéa)

Trouver un fournisseur → `supplier-sourcing`. Combien commander et quand → `demand-forecasting`. Payer l'acompte sans se mettre à sec → `cash-flow-forecasting`. Ici : **passer la commande proprement, contrôler ce qui arrive, et noter si le fournisseur tient parole.**

## 1. Le bon de commande (PO)

Toujours un bon de commande écrit, même avec un fournisseur sur WhatsApp ou Alibaba. Il évite 90 % des disputes. Modèle (en anglais pour l'étranger) :

```
PURCHASE ORDER  PO-2027-001            Date: [JJ/MM/AAAA]
Buyer: [Nom EI / marque], [adresse], SIRET [n°], [e-mail]
Supplier: [société], [contact]

| Our ref | Supplier ref | Description (exact spec) | Qty | Unit price | Total |
|---------|--------------|--------------------------|-----|------------|-------|
| GLP3RT-5 | ...         | [molecule] 5 mg, lyophilized, 10 vials/kit, purity ≥ [x] % HPLC | 20 kits | ... | ... |

Currency: [EUR/USD]    Incoterm: [DAP Paris / DDP / EXW...]
Payment: [x] % deposit, balance [before shipping / on receipt]
Required documents: batch number on each vial, certificate of analysis per batch
  (HPLC + MS), [CE declaration of conformity + EU labelling for Glykéa devices]
Packaging/labels: [exact wording, e.g. "For Research Use Only"]
Ship to: [adresse]     Requested ship date: [date]
Please confirm PO number, quantities, price and ship date within 2 business days.
```

Règles :
- **Spécification exacte** sur chaque ligne (dosage, format, pureté minimale, conditionnement, étiquette). Ce qui n'est pas écrit ne peut pas être réclamé.
- **Incoterm explicite.** EXW ou FOB = transport, douane et TVA à l'import à la charge de l'acheteur : demander le coût total rendu avant de comparer deux prix. Faire confirmer par le transitaire ou le comptable le traitement de la TVA à l'import (la franchise en base 293 B ne dispense pas de la TVA payée à la douane).
- **Acompte** : limiter le premier ordre chez un nouveau fournisseur ; payer par un moyen qui laisse une trace et un recours (éviter les virements vers un compte personnel ou un pays différent de celui de la société).
- Garder l'**accusé de réception** du fournisseur (réponse écrite reprenant PO, quantités, prix, date). Sans réponse sous 2 jours ouvrés : relancer, ne pas payer.

## 2. Exigences par marque

- **Novalyx** : numéro de lot sur chaque flacon, **rapport d'analyse (COA) par lot** fourni par le fournisseur, et le lot reste **en quarantaine jusqu'au résultat de l'analyse indépendante** que la boutique affiche. Aucun document fournisseur ne doit contenir de mention d'usage humain, de dosage ou d'effet : si c'est le cas, ne pas le publier tel quel. Les étiquettes restent « Research Use Only ».
- **Aqualyx** : spécification de l'eau (bactériostatique : alcool benzylique 0,9 % ; eau stérile, etc.), lot et date de péremption, certificat de lot.
- **Glykéa** : seringues et autres **dispositifs médicaux** : exiger le marquage CE, la déclaration UE de conformité, le nom du mandataire européen si le fabricant est hors UE, l'étiquetage et la notice en français, lot et date de péremption. Sans ces documents, ne pas mettre en vente. Pour les produits non médicaux (lingettes, pochettes), fiche technique et, pour les lingettes alcoolisées, fiche de données de sécurité. Aucune allégation de santé dans les fiches reprises sur le site.

## 3. À la réception : contrôle en 6 points

Faire le contrôle **le jour de l'arrivée**, en filmant l'ouverture du carton (preuve pour le fournisseur et le transporteur).

1. **État du colis** : carton écrasé, mouillé, ouvert → photos avant d'ouvrir ; réserves écrites auprès du transporteur s'il est encore là.
2. **Compter** chaque ligne contre le bon de commande et la liste de colisage.
3. **Lots et dates** : noter chaque numéro de lot et date de péremption ; un lot non annoncé ou une date trop courte = à signaler.
4. **Documents** : COA par lot (Novalyx/Aqualyx), documents CE (Glykéa) présents et cohérents avec les lots reçus.
5. **Défauts** : flacons cassés, descellés, étiquettes erronées, emballages stériles abîmés → mis de côté, **jamais dans le stock vendable**, photos + message au fournisseur dans les 48 h avec le numéro de PO pour avoir un avoir ou un remplacement.
6. **Quarantaine puis mise en stock** : Novalyx reste invendable jusqu'au rapport d'analyse indépendant. Ensuite seulement, mettre le site à jour en suivant la checklist `add-product` : `START_STOCK` et `START_DATE` du produit dans `api/stock.mjs` (remettre `MANUAL_SOLD` à 0 pour un nouveau lot), statut et prix identiques dans `src/App.jsx` et `api/checkout.mjs`. Ne pas modifier le site sans l'accord du fondateur.

Livraison partielle : noter la quantité reçue par ligne, laisser le bon de commande « ouvert » pour le reste, ne payer le solde que sur ce qui est reçu conforme.

## 4. Fiche fournisseur (une ligne par commande)

Dans un tableau simple : PO, date de commande, date promise, date reçue, quantité commandée, quantité reçue conforme, défauts, documents OK (oui/non), coût total rendu par unité.

Tous les 3 mois (ou après 3 commandes), calculer :

| Indicateur | Calcul | Seuil d'alerte |
|---|---|---|
| Ponctualité | commandes reçues à la date promise ÷ commandes | < 90 % |
| Taux de service | unités reçues conformes ÷ unités commandées | < 95 % |
| Défauts | unités défectueuses ÷ unités reçues | > 2 % (pour du verre ou du stérile, viser bien moins) |
| Écart de délai | délai réel − délai annoncé | > quelques jours, répété |
| Documents | lots reçus avec COA/CE complets ÷ lots | < 100 % = problème sérieux |

Un fournisseur sous les seuils : en parler avec les chiffres (« 3 flacons cassés sur 200 sur les deux dernières commandes »), demander une action précise, et préparer une seconde source avec `supplier-sourcing` si rien ne change. Ajouter la marge de délai réelle dans `demand-forecasting`.

## 5. À éviter

- Commander sur un simple « ok » par message, sans bon de commande ni accusé.
- Mettre en vente un lot avant analyse (Novalyx) ou sans documents CE (Glykéa).
- Accepter de déclarer une valeur ou une nature fausse à la douane pour « économiser » : c'est l'acheteur qui en porte le risque.
- Reprendre sur le site un texte fournisseur contenant des allégations médicales ou des dosages.

## 6. Ce que tu rends au fondateur

Selon le besoin : le bon de commande prêt à envoyer (FR ou EN), la checklist de réception remplie avec les écarts et le message au fournisseur déjà rédigé, ou la fiche de notation des fournisseurs avec 1 à 3 décisions proposées.
