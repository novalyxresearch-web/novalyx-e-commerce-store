---
name: return-fraud-prevention
description: Use when a Novalyx, Aqualyx or Glykéa return or refund claim looks doubtful (empty or light parcel, wrong or used item sent back, damage photo that seems edited or AI-made, "colis jamais reçu" with a delivered status, the same customer claiming again), or when setting up proof-keeping at dispatch and at return arrival so disputes, Colissimo claims and médiation can be won, while respecting French withdrawal and conformity rights and never accusing a customer on one signal.
---

<!-- Adapted from "return-fraud-prevention" in finsilabs/awesome-ecommerce-skills (MIT licence, https://github.com/finsilabs/awesome-ecommerce-skills).
     Rewritten for a small French shop shipping by Colissimo, French consumer law (Code de la consommation L221-18 to L221-28, L217-3 and following, L216-4)
     and RGPD. Removed: third-party AI-detection website link, per-item return fee (not allowed for the French withdrawal right), US statistics.
     Standalone, no reference files, no installs. Not legal advice. -->

# Prévenir la fraude aux retours (sans pénaliser les clients honnêtes)

La fraude aux retours : un colis vide ou un autre produit renvoyé contre un remboursement, un dommage inventé (photo retouchée ou générée par IA), un « jamais reçu » alors que le colis a été livré. Face à un litige (Stripe, médiateur de la consommation, Colissimo), une seule question compte : **le vendeur peut-il prouver ce qu'il a envoyé et ce qu'il a reçu ?** Cette compétence met en place les preuves, puis une réponse proportionnée.

Toujours lire d'abord `returns-management` (droits du client) : la prévention de la fraude ne réduit **jamais** ces droits.

## 1. Les droits qui restent intacts

- **Rétractation 14 jours** (L221-18) pour les produits éligibles. Remboursement de toutes les sommes payées, livraison initiale au tarif standard comprise, sous 14 jours (L221-24). Le vendeur **peut différer** le remboursement jusqu'à réception du produit ou preuve d'expédition par le client, selon ce qui arrive en premier.
- Pas de frais de retour « par article » ni de pénalité : seuls les frais directs de renvoi peuvent rester au client, s'il en a été informé avant l'achat (L221-23).
- Le client répond de la **dépréciation** due à des manipulations allant au-delà de ce qui est nécessaire pour vérifier le produit (L221-23) : c'est la base légale si un produit revient abîmé ou incomplet, à condition de pouvoir le prouver.
- Exception : produits scellés ne pouvant être renvoyés pour raisons d'hygiène ou de protection de la santé, une fois descellés (L221-28 5°). Concerne les flacons Novalyx/Aqualyx ouverts et les articles stériles Glykéa ouverts, si c'est bien indiqué dans les CGV et sur la page produit.
- **Garantie de conformité** (L217-3 et suivants) : un défaut qui apparaît dans les 24 mois est présumé exister à la livraison. On peut demander des éléments raisonnables (photo, numéro de lot), pas une preuve impossible.
- Le risque de transport reste au vendeur jusqu'à la remise du colis au client (L216-4) : un « non reçu » se traite avec Colissimo, pas en accusant le client.

## 2. Garder la preuve au départ (à chaque commande)

1. Photo du colis **ouvert** (produits, lot, quantité, kit de 10 flacons pour Novalyx), puis **fermé** avec l'étiquette lisible.
2. **Poids** du colis noté dans l'e-mail de commande (réponse à l'e-mail de `api/notify.mjs`) avec le numéro de suivi.
3. Pour les commandes de valeur élevée : proposer l'option « Livraison sécurisée » (signature) déjà présente dans la boutique.
4. Conserver ces éléments au moins 13 mois (délai de litige carte), puis les supprimer.

## 3. Garder la preuve à l'arrivée d'un retour

1. **Une vidéo continue** sans coupure : étiquette du colis retour, colis fermé (scotch, état), ouverture, contenu complet. Sans montage.
2. Peser le colis et comparer au poids d'envoi.
3. Noter dans le fil d'e-mails de la commande : date, état, contenu, poids, écart éventuel. **Avant** toute discussion de remboursement.
4. Mettre le produit en quarantaine (voir `returns-management`), ne rien jeter tant que le dossier n'est pas clos.

Sans vidéo d'arrivée, il est presque impossible de prouver un colis vide : c'est la règle à corriger en premier, pas le client à soupçonner.

## 4. Vérifier une réclamation avec photos (vérifier la réclamation, pas la personne)

Demander poliment, comme pour tout client :
1. Le **fichier original** de la photo (pas une capture d'écran transférée, qui efface les métadonnées).
2. Plusieurs angles, avec un objet de référence (pièce, carte, règle) à côté du défaut.
3. Le **numéro de lot** visible sur l'étiquette.
4. Une nouvelle photo ou courte vidéo avec un détail choisi par la boutique (ex. un papier avec le numéro de commande écrit à la main à côté du produit).

Un client de bonne foi fournit cela en quelques minutes. Un refus ou un silence n'est **pas une preuve** de fraude, seulement une raison d'examiner plus attentivement.

Photos possiblement retouchées ou générées par IA : signes à regarder (texte d'étiquette illisible ou incohérent, lot qui n'existe pas, ombres et reflets incohérents, filigrane). Aucun outil de détection n'est fiable : un score ne sert qu'à décider quel dossier regarder en premier, jamais à refuser ni à accuser.

## 5. Repérer un schéma (avec un petit volume, à la main)

- Les signaux qui comptent : même adresse ou même e-mail avec plusieurs réclamations, réclamations concentrées sur les produits les plus chers, écart de poids, lot réclamé qui n'a jamais été envoyé à ce client.
- Tenir une **note interne courte** par dossier (date, commande, faits constatés, décision). Pas de liste noire partagée, pas de jugement sur la personne. Base RGPD : intérêt légitime de défense en cas de litige ; durée limitée ; le client peut demander l'accès à ses données (voir `rgpd-shop`).

## 6. Répondre de façon proportionnée

| Situation | Réponse |
|---|---|
| Retour conforme | Remboursement dans les délais légaux, sans discuter |
| Produit renvoyé abîmé par manipulation excessive (preuve vidéo) | Remboursement diminué de la dépréciation, avec explication et photos |
| Colis retour vide ou mauvais produit (vidéo + poids) | Expliquer les constats au client, demander une explication, proposer de renvoyer le bon produit ; remboursement en attente du produit réel |
| « Jamais reçu » mais statut livré | Demander de vérifier boîte, voisins, gardien ; ouvrir une réclamation Colissimo ; preuve de livraison ou signature ; jamais d'accusation |
| Photo douteuse, client ne répond pas aux vérifications | Rester factuel, rappeler ce qui est nécessaire pour traiter la demande, garder le dossier |
| Désaccord persistant | Proposer le **médiateur de la consommation** indiqué dans les CGV ; pour un litige carte, répondre dans Stripe avec les preuves (voir `fraud-chargebacks`) ; plainte seulement si fraude claire et documentée |

Modèle de message (constat neutre) :

> Bonjour, nous avons bien reçu votre retour le [date]. À l'ouverture (vidéo conservée), le colis contenait [constat] et pesait [x g], contre [y g] à l'envoi le [date]. Pour finaliser votre demande, pourriez-vous nous indiquer ce qui a été renvoyé ? Nous restons disponibles pour trouver une solution.

## 7. À ne pas faire

- Accuser un client sur un seul signal (score IA, intuition, silence).
- Rembourser une réclamation de valeur élevée avant d'avoir vérifié l'arrivée, juste pour clore le ticket.
- Rendre le retour plus difficile pour tout le monde (formulaires inutiles, frais) : c'est illégal pour la rétractation et ça fait fuir les clients honnêtes.
- Revendre un flacon descellé ou un article stérile ouvert, même si le client « affirme » ne pas l'avoir utilisé.
- Inventer des preuves après coup ou modifier une photo : le dossier doit être authentique.

Compétences liées : `returns-management`, `fraud-chargebacks`, `shipping-tracking`, `rgpd-shop`.
