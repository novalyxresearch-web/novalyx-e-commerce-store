---
name: packaging-shipping
description: Use when choosing or changing the box, mailer, padding or cold pack for Novalyx, Aqualyx or Glykéa parcels, when vials arrive broken or a parcel costs more than planned, when setting up the packing corner and the stock of packing supplies, or when working out the real packaging + postage cost per order (to check ZONE_RATE in src/App.jsx and api/checkout.mjs). Glass vials, lab waters, sterile syringes, alcohol wipes, cooling pouches; Colissimo weight brackets, size limits, customs forms. Not tracking or delivery problems (shipping-tracking).
---

<!-- Adapted from "package-fit-optimization" and "order-fulfillment-workflow" in finsilabs/awesome-ecommerce-skills
     (MIT licence, https://github.com/finsilabs/awesome-ecommerce-skills).
     Rewritten for a solo founder shipping by Colissimo from Paris with a custom React/Vite shop on Vercel.
     US carriers, dimensional-weight code, ShipStation/Shippo/3PL parts and external benchmark links removed;
     standalone, no reference files, no installs. -->

# Emballage & coût d'envoi (Novalyx, Aqualyx, Glykéa)

Le but : **le plus petit emballage qui protège vraiment**, au coût total le plus bas (port + matériel + temps + casse), et un coin d'emballage où rien ne manque. Le suivi, les retards et les litiges colis sont dans `shipping-tracking` ; les preuves vidéo à l'envoi dans `return-fraud-prevention`.

## 1. Ce qu'il faut savoir avant de conseiller

- Le fondateur emballe et dépose lui-même, en Colissimo, depuis Paris. Pas d'entrepôt, pas de logiciel d'expédition : il n'en faut pas à ce volume.
- Les frais facturés au client sont `ZONE_RATE`, `BAC_ONLY_FR`, `SIGNATURE_FR`, `secureFee`, `FREE_SHIP_MIN` dans **`src/App.jsx` et `api/checkout.mjs`** (identiques des deux côtés) et le tableau tapé à la main de la page Livraison. Un changement d'emballage qui change la tranche de poids peut rendre ces frais faux : vérifier les trois endroits.
- Colissimo France facture surtout **au poids réel par tranche** (jusqu'à 250 g, 500 g, 750 g, 1 kg, 2 kg…), dans des limites de taille (en standard, environ 150 cm pour longueur + largeur + hauteur, 100 cm pour le plus grand côté). Les tarifs et limites changent chaque année : **toujours vérifier la grille en vigueur sur laposte.fr** avant de donner un chiffre. Ne jamais inventer un tarif.
- Quelques grammes au-dessus d'une tranche coûtent la tranche suivante. Peser chaque format de colis **emballé et fermé** (balance de cuisine au gramme).

## 2. Les règles par produit

| Produit | Risque | Emballage conseillé |
|---|---|---|
| **Novalyx** : kit de 10 flacons en verre (lyophilisat) | Casse, flacon descellé, étiquette de lot illisible | Boîte rigide (carton double cannelure ou boîte postale renforcée), flacons calés **sans contact verre contre verre** (insert alvéolé, mousse découpée ou papier froissé serré), flacon debout. Pas d'enveloppe à bulles seule. Étiquette « Research Use Only » sur les flacons/la boîte comme sur le site ; aucune mention d'usage humain, de dose ou de bénéfice sur ou dans le colis. |
| **Eau bactériostatique / eaux de labo** (Novalyx, Aqualyx) | Fuite, casse | Flacon dans un sachet zip étanche + calage ; boîte rigide si verre. Commandée seule en France : vérifier que le colis reste dans la tranche prévue par `BAC_ONLY_FR`. |
| **Glykéa** : seringues stériles | Emballage stérile percé ou écrasé, date de péremption | Laisser chaque seringue dans son emballage stérile d'origine, boîte rigide si volume, expédier le lot qui périme en premier (FEFO, voir `demand-forecasting`). Un emballage stérile abîmé = ne pas l'envoyer. |
| **Glykéa** : lingettes alcoolisées | Produit inflammable | Petites quantités en sachets individuels : généralement acceptées en France, mais **vérifier la liste des marchandises interdites ou réglementées de La Poste** avant tout envoi en volume, en Outre-mer (avion) ou à l'international. |
| **Glykéa** : pochettes isothermes, patchs | Écrasement, pli | Enveloppe cartonnée rigide ou petite boîte : ce sont des objets légers, souvent la tranche la plus basse. |

Règle commune : un colis doit survivre à **une chute d'environ 1 m sur chaque face** et à un colis lourd posé dessus. Tester chaque nouveau format une fois (avec des flacons vides ou de rebut), jamais avec du stock vendable.

## 3. Choisir le format : la méthode simple

1. **Lister les commandes types** (80 % des envois) : 1 kit, 2 kits, kit + eau, eau seule, petit colis Glykéa, gros colis Glykéa.
2. Pour chacune, garder **2 ou 3 formats d'emballage maximum** au total pour toute la boutique. Moins de formats = moins de stock de cartons et moins d'erreurs.
3. Pour chaque commande type, noter dans un tableau : format, poids emballé, tranche Colissimo, coût du matériel (carton + calage + scotch + étiquettes), coût du port, temps d'emballage.
4. Comparer avec ce que le client paie (`ZONE_RATE` etc.). Si le coût réel dépasse le prix facturé sur une commande type fréquente, le dire au fondateur avec les chiffres et proposer : un format plus léger, un autre calage, ou un ajustement du tarif (dans les deux fichiers + page Livraison).
5. Si la casse ou les réclamations « abîmé » dépassent environ 1 commande sur 100, renforcer avant d'économiser.

Ne pas choisir le plus petit carton à l'aveugle : un carton trop juste pour du verre coûte plus cher en casse et en remboursement qu'une tranche de poids au-dessus.

## 4. Le coin d'emballage et les fournitures

- Tout au même endroit : cartons des 2–3 formats, calage, sachets zip, scotch, cutter, balance, étiquettes RUO, CN23 vierges, téléphone pour la photo/vidéo.
- **Stock minimum de fournitures** = environ 2 semaines de commandes au rythme actuel ; recommander quand on passe dessous (même logique que `demand-forecasting`, en plus simple).
- Préparer les commandes **en série** une fois par jour (à heure fixe avant le dépôt) : lire chaque commande, prélever, vérifier le lot, emballer, photo, étiquette. Cocher la commande comme expédiée seulement une fois le colis déposé.
- Contrôle anti-erreur à chaque colis : nom du produit + format + quantité + numéro de lot relus **contre l'e-mail de commande** (`api/notify.mjs` ou facture BTCPay) avant de fermer. Noter le lot expédié par commande : indispensable en cas de rappel ou de réclamation.

## 5. Envois hors France

- **Outre-mer et hors UE** : déclaration en douane CN22/CN23 obligatoire. La description doit être **exacte et précise** (nature réelle du produit, quantité, valeur réellement payée). Ne jamais conseiller une description vague, une valeur minorée ou la mention « cadeau » : c'est une fausse déclaration, et c'est la cause n° 1 des saisies.
- Glykéa et Aqualyx : vérifier que le produit est autorisé à l'import dans le pays avant d'ouvrir la zone. Novalyx : les CGV laissent la conformité à l'acheteur hors UE, mais la déclaration en douane reste celle du vendeur et doit être juste.
- Les liquides et produits inflammables ont plus de restrictions en avion : vérifier avant d'ouvrir une zone.

## 6. À éviter

- Proposer un logiciel payant d'expédition ou un logisticien (3PL) tant que les envois tiennent en moins d'une heure par jour.
- Changer d'emballage sans repeser et sans revérifier les frais facturés.
- Un emballage « discret » qui cache la nature du contenu au transporteur ou aux douanes.
- Toute mention marketing de santé, de résultat ou de dosage sur un flyer glissé dans le colis (Novalyx : RUO uniquement ; Glykéa : aucune allégation de santé).

## 7. Ce que tu rends au fondateur

Un tableau court lisible sur téléphone : commande type → emballage → poids → tranche → coût réel → prix facturé → écart, plus au maximum 3 actions concrètes (ex. « passer le kit seul en boîte X : 480 g au lieu de 520 g, tranche 500 g »). Rien n'est modifié sur le site sans son accord.
