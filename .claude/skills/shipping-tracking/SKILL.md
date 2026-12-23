---
name: shipping-tracking
description: Use when a Novalyx, Aqualyx or Glykéa order ships or a parcel has a problem (tracking number to send, late, lost, damaged, "avisé", returned to sender, stuck in customs, Outre-mer or outside the EU), when writing shipping-confirmation or delay emails, or when checking that delivery times, rates and transport-risk wording agree across the Livraison page, FAQ, CGV, checkout and api/*.mjs. French delivery law (L216-1 to L216-6), Colissimo claims, no automatic tracking app needed.
---

<!-- Adapted from "shipment-tracking" in finsilabs/awesome-ecommerce-skills (MIT licence, https://github.com/finsilabs/awesome-ecommerce-skills).
     Rewritten for a custom React/Vite shop on Vercel shipping by Colissimo from Paris, French/EU consumer law and brand guardrails.
     Shopify/WooCommerce/AfterShip/EasyPost parts removed; standalone, no reference files, no installs. -->

# Expédition & suivi de colis (Novalyx, Aqualyx, Glykéa)

## Comment la boutique expédie aujourd'hui (à vérifier dans le code avant de conseiller)

- Le colis part en **Colissimo** depuis Paris. Le fondateur prépare et dépose les colis lui-même.
- `api/notify.mjs` envoie l'e-mail de commande au vendeur avec « À faire : préparer le colis, expédier, puis envoyer le numéro de suivi au client ». **Le numéro de suivi est envoyé à la main**, en répondant à cet e-mail.
- `api/followup.mjs` sert aux e-mails de suivi programmés : un envoi complémentaire, un flacon manquant renvoyé…
- Les frais : `ZONE_RATE`, `BAC_ONLY_FR`, `SIGNATURE_FR`, `secureFee` et `FREE_SHIP_MIN` existent **à la fois** dans `src/App.jsx` et `api/checkout.mjs`, et doivent rester identiques. La page Livraison (`ShippingPage`) affiche en plus un tableau des tarifs **tapés à la main** : il doit lui aussi correspondre à `ZONE_RATE`.
- Les délais apparaissent dans la FAQ, sur la page Livraison, dans l'article 5 des CGV, dans les textes du panier et en DE/NL dans le dictionnaire de traduction. Changer un texte EN oblige à mettre à jour sa clé DE/NL.

Il n'y a pas d'outil de suivi automatique, et il n'en faut pas à ce volume. Un vrai processus manuel bien tenu suffit. N'en proposer un que si les « où est ma commande ? » prennent plus d'environ 30 min par jour.

## 1. À l'expédition : la routine en 5 points

1. Vérifier la commande : produits, quantités, kit de 10 flacons pour Novalyx, lot, adresse complète, option « Livraison sécurisée » (signature + R2) payée ou non.
2. Photo du colis ouvert puis fermé, avec l'étiquette visible. C'est la preuve en cas de litige ou de chargeback, à garder au moins 13 mois.
3. Déposer le colis et garder la **preuve de dépôt** (ticket ou scan Colissimo).
4. Envoyer l'e-mail d'expédition **le jour même** (modèle plus bas). Le site promet « expédié sous 24 h » : c'est un engagement.
5. Noter dans le tableau de suivi : n° de commande, date de dépôt, n° de suivi, zone, signature oui/non.

## 2. Modèles d'e-mail (à adapter, sans promesse impossible à tenir)

**Expédition (FR)**
> Objet : Votre commande {n°} est partie 📦
> Bonjour {prénom},
> Votre commande {n°} a été remise à Colissimo aujourd'hui.
> Numéro de suivi : {n° de suivi}. Suivi : https://www.laposte.fr/outils/suivre-vos-envois?code={n° de suivi}
> Délai habituel : {délai de la zone, le même que sur la page Livraison}.
> Si le suivi ne bouge pas pendant 48 h ou si vous recevez un avis de passage, répondez simplement à cet e-mail.
> {Signature de la marque}

**Shipping (EN)** : même structure, « has been handed to Colissimo today », même lien.

**Retard (rédigé par nous, avant que le client ne s'inquiète)**
> Votre colis {n°} est un peu en retard chez Colissimo : dernier passage enregistré le {date}. Nous avons ouvert une enquête auprès du transporteur. Si rien ne bouge d'ici le {date + quelques jours ouvrés}, nous vous renvoyons la commande ou nous vous remboursons, comme vous préférez.

Règles : toujours le vrai délai de la page Livraison ; jamais « livré demain garanti » ; pas d'urgence inventée. Les e-mails transactionnels ne demandent pas de consentement marketing. N'y ajoutez donc pas de promo (voir le skill `emails`).

**Garde-fous de marque dans tous les messages**
- Novalyx : produits « pour la recherche uniquement (RUO) ». Jamais de conseil d'usage, de dose ou de reconstitution dans un e-mail de livraison, même si le client le demande. Rappeler la conservation seulement avec le texte déjà publié sur le site (« avant reconstitution : à sec, à l'abri de la lumière… »).
- Glykéa : aucune allégation de santé. Si un client écrit qu'il a « besoin des capteurs pour sa glycémie demain », répondre sur la logistique seulement. Ne jamais stocker ni réutiliser ce détail de santé (voir `rgpd-shop`).
- Aqualyx : eaux de laboratoire, pas de promesse d'usage médical.

## 3. Incidents : quoi faire et ce que dit la loi

Ce qui s'applique aux **consommateurs** (Code de la consommation, articles d'ordre public : une clause contraire des CGV est sans effet) :

| Règle | Article | Conséquence pratique |
|---|---|---|
| Le vendeur doit indiquer une date ou un délai de livraison. Sans indication, c'est 30 jours maximum après la commande. | L216-1 | Les délais affichés engagent. « Estimations » ne permet pas de dépasser largement sans réagir. |
| En cas de retard, le client peut mettre le vendeur en demeure de livrer dans un délai raisonnable. Sans livraison à cette date, il peut résoudre le contrat. Il peut le faire tout de suite si la date était essentielle. | L216-2 | Proposer un renvoi ou un remboursement avant d'en arriver là. |
| Après résolution, remboursement de **toutes** les sommes versées, frais de livraison compris, au plus tard 14 jours après. Au-delà, majorations légales. | L216-3 | Rembourser vite, par le moyen de paiement d'origine. |
| Le **risque de perte ou d'endommagement passe au client quand il prend physiquement possession** du colis, lui ou une personne qu'il a désignée. Le transporteur choisi par le vendeur ne compte pas. | L216-4 | Un colis perdu ou abîmé en route est **notre** problème, en France, dans l'UE et hors UE, pour un consommateur. |
| Exception : si le client a lui-même choisi un transporteur que nous ne proposions pas, le risque passe à la remise à ce transporteur. | L216-5 | Ne s'applique pas à Colissimo, que nous proposons nous-mêmes. |

Avec un **acheteur professionnel** (B2B, voir `b2b-wholesale`), le transfert du risque peut être convenu autrement, mais seulement s'il est écrit dans des conditions pro séparées, acceptées par ce client.

**Cas par cas**

- **Suivi bloqué 48 h et plus** : vérifier sur laposte.fr. Ouvrir une réclamation ou une enquête Colissimo depuis l'espace pro ou le service client, avec la preuve de dépôt, puis prévenir le client (modèle « Retard »).
- **Colis déclaré perdu**, ou bloqué sans nouvelle au-delà du délai d'enquête Colissimo : renvoyer la commande à nos frais ou rembourser, au choix du client. Ne pas attendre la fin de la réclamation transporteur pour le faire : l'indemnisation Colissimo est **notre** affaire, pas celle du client. Vérifier les délais et plafonds de réclamation dans les conditions Colissimo en vigueur : ils changent, ne pas les citer de mémoire.
- **Livré mais le client dit ne rien avoir reçu** : demander de vérifier boîte, voisins, gardien et point de retrait. Récupérer la preuve de livraison (signature si option R2). Ouvrir une réclamation. Pour une commande payée par carte, préparer les preuves d'un éventuel litige Stripe (voir `fraud-chargebacks`).
- **Colis abîmé ou produit cassé à l'arrivée** : demander des photos du carton et du produit. Remplacement ou remboursement (garantie de conformité, voir `returns-management`). Réclamation Colissimo avec ces photos.
- **Avisé / en instance au bureau de poste** : rappeler au client le délai de retrait indiqué sur l'avis. S'il ne retire pas et que le colis revient, proposer un renvoi, frais de réexpédition à sa charge, ou un remboursement des produits.
- **Mauvaise adresse donnée par le client** : renvoi possible à ses frais. Garder l'adresse saisie au checkout comme preuve.
- **Outre-mer** : délais longs et variables (page Livraison : 6–18 jours). Possibles taxes locales (octroi de mer) à la charge du destinataire : le dire **avant** l'achat, pas après.
- **Hors UE** : l'acheteur vérifie que l'import est légal chez lui et paie droits et taxes. Un colis **saisi ou détruit par la douane** parce que l'import est interdit peut être exclu du remboursement, si c'est écrit clairement avant l'achat. En revanche, une **perte ou une casse en transport** reste à notre charge pour un consommateur (L216-4). Ne jamais écrire « les envois hors UE voyagent aux risques de l'acheteur » sans cette nuance.

## 4. Contrôle de cohérence (à lancer à chaque changement de tarif, de délai ou de transporteur)

1. `grep -n "ZONE_RATE\|BAC_ONLY_FR\|SIGNATURE_FR\|secureFee\|FREE_SHIP_MIN" src/App.jsx api/checkout.mjs` : mêmes valeurs des deux côtés.
2. Le tableau `zones` de `ShippingPage` affiche les mêmes montants que `ZONE_RATE`, avec la même virgule et le même « € ».
3. Les délais sont identiques dans la FAQ (texte de base **et** branche `CONFIG.BTC_ON`), la page Livraison, l'article 5 des CGV et les textes du panier. Vérifier en FR, EN, DE et NL.
4. La règle du risque est formulée de la même façon partout : « transféré quand vous prenez physiquement possession du colis ». Aucune page ne doit dire « dès l'expédition » ni « aux risques de l'acheteur » pour la perte ou la casse.
5. Aucun texte n'annonce une livraison offerte si `FREE_SHIP_MIN` vaut 0. Regarder la barre « Plus que … pour la livraison offerte », les branches non-BTC et les traductions.
6. Les branches de texte inactives (par ex. `CONFIG.BTC_ON ? … : …`) ne doivent pas contenir de clause illégale : elles reviendraient en ligne au prochain changement de configuration.

Ne rien modifier sur le site sans l'accord du fondateur. Lister chaque écart avec son fichier, le texte en cause et la correction proposée.

## 5. Plus tard, si le volume augmente (optionnel)

- Un fichier simple (Google Sheet ou CSV) avec n° de commande, n° de suivi, statut et date : il suffit pour suivre les retards en 2 minutes par jour.
- Automatisation possible : une fonction `/api` qui interroge l'API de suivi officielle de La Poste (clé développeur à demander sur le portail développeur La Poste), lancée par un cron Vercel protégé par un secret (voir `bot-protection`). Elle enverrait l'e-mail « Retard » quand un colis ne bouge plus. À ne construire que si le fondateur le demande. Ne jamais mettre de clé dans le code front.
- Données personnelles : le n° de suivi est lié à une personne. Le garder avec la commande, pour la même durée que les pièces comptables, et ne le transmettre à aucun outil tiers sans l'inscrire au registre (`rgpd-shop`).
