# Règles : de la structure de coûts au modèle de vente

> Statut : **proposition de méthode, à valider par les Sales et la direction.** Ces règles
> ne fixent aucun prix. Elles disent quelle **forme** de prix recommander à partir de la
> **forme** des coûts, du besoin du client et du partage du risque.
> Les modèles eux-mêmes sont décrits dans `modele-economique/modeles-prix.md`.

## 1. Lire la structure de coûts (sortie du classeur)
Pour le scénario central, relève :
- **la part ponctuelle** (build, fin de vie) et **la part récurrente** (run) ;
- dans le run, **la part fixe** et **la part variable** ;
- **l'inducteur principal** : celui qui explique la plus grande part du coût variable ;
- **les engagements** que nous prenons auprès de tiers (réservations, licences, matériel) ;
- **l'écart de coût** entre les scénarios bas et haut.

## 2. Choisir la métrique de prix
La métrique est l'unité sur laquelle le client paie (utilisateur, site, dossier traité…).
Retiens une métrique qui remplit **les trois conditions** :
1. **Le client la comprend et la maîtrise** : il peut la prévoir et la compter lui-même.
2. **Elle suit la valeur** pour le client (donnée A2 de la fiche) : plus il l'utilise,
   plus il gagne.
3. **Elle suit notre inducteur principal** : quand elle augmente, nos coûts augmentent
   dans le même sens.

Si l'inducteur principal n'est pas compréhensible par le client (ex. des tokens), **ne le
facture pas tel quel** : traduis-le dans une unité métier (requête, dossier, document,
utilisateur actif) et mesure pendant le POC le rapport entre les deux. Ce rapport est
une hypothèse tant qu'il n'est pas mesuré.

## 3. Choisir la forme du prix
| Structure de coûts constatée | Forme recommandée | Garde-fou à prévoir |
|---|---|---|
| Surtout ponctuelle, périmètre stable | Forfait | Périmètre exclu, gestion des changements |
| Surtout ponctuelle, périmètre incertain | Phase d'étude au forfait, puis forfait ou régie | Décision de passage écrite |
| Récurrente, surtout fixe | Abonnement à prix fixe | Durée minimale, révision annuelle |
| Récurrente, surtout variable, inducteur prévisible | Abonnement **par paliers** sur la métrique | Bornes de paliers alignées sur nos scénarios |
| Récurrente, variable, inducteur imprévisible | Abonnement avec volume inclus + dépassement à l'unité | Plafond ou alerte de consommation pour le client |
| Engagements fixes chez un tiers | Engagement minimal du client de même durée | Pas d'engagement de notre côté sans engagement en face |
| Build important, client qui veut du fonctionnement (OpEx) | Mise en place étalée dans l'abonnement | Durée d'engagement ≥ durée d'amortissement, coût de financement (X-05) compté, indemnité de sortie anticipée |

En AO, le cadre de prix de l'acheteur (BPU, DPGF) **prime** : la méthode sert alors à
vérifier la rentabilité dans ce cadre, pas à le contester.

## 4. Règles de simplicité
- **Au plus deux composantes** de prix (ex. mise en place + abonnement).
- **Une seule métrique** variable.
- **Peu de paliers** : chaque palier doit correspondre à un changement réel de nos coûts.
- Le client doit pouvoir **calculer sa facture lui-même** à partir de ses volumes.
  Test : l'expliquer en trois phrases à un acheteur non technique (voir `profil-client`).

## 5. Tester la rentabilité (avec la grille, dans `modele-economique`)
Pour chaque modèle candidat (au plus deux) :
1. Calcule le chiffre d'affaires avec les prix de la grille validée, dans **chaque scénario**.
2. Calcule la marge = chiffre d'affaires − coût complet du même scénario.
3. Retiens le modèle qui :
   - reste **au-dessus de la marge minimale de la grille dans le scénario bas** ;
   - donne **la meilleure marge dans le scénario central** ;
   - et dont le risque restant est **écrit** : qui paie si le scénario haut se réalise
     côté coûts, ou si le scénario bas se réalise côté revenus.
4. Si aucun modèle ne respecte la marge minimale dans le scénario bas : ne pas baisser le
   seuil. Proposer un engagement de volume minimal, revoir la variante de solution
   (étape 5 du skill) ou remonter une dérogation au valideur désigné dans la grille.

## 6. Contrôle « valeur »
Le prix total ne doit pas dépasser la valeur attendue par le client (A2) sur la même
période. Si c'est le cas, le problème vient de la solution ou du périmètre, pas du modèle :
le signaler à l'avant-vente.
