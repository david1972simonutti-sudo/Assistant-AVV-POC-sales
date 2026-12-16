---
name: modele-economique
description: Choisit le modèle de prix adapté à une opportunité (forfait, régie, abonnement, à l'usage ou mixte) et produit un chiffrage justifié à partir de la grille de prix en vigueur, versionnée et datée, sans jamais inventer de chiffre. À utiliser pour tout chiffrage, devis, offre financière, BPU/DPGF, prix de POC ou comparaison de modèles.
when_to_use: Exemples de demandes – chiffrer ; prix ; devis ; tarif ; TJM ; forfait ; régie ; abonnement ; à l'usage ; BPU ; DPGF ; modèle économique
---

# Modèle économique

> La grille est conçue dans un projet séparé (modèles de prix à marge équivalente) et
> validée par les Sales. Ce skill la **lit et l'applique** : il ne la crée pas, ne la
> corrige pas et ne recalcule pas l'équivalence de marge entre modèles. Si une grille
> semble incohérente, signale-le aux Sales au lieu de la corriger.

## 0. Vérifier les données d'entrée
Lis la section « Données d'entrée du modèle économique » de `opportunite.md`. Si la
complétude est « Incomplet », ne propose pas de modèle : lance `cadrage-echange` pour
collecter les données manquantes. Si elle est « Exploitable avec hypothèses », liste ces
hypothèses dans le livrable.

Lis aussi `livrables/<phase>/cout-solution.md` (skill `cout-solution`). S'il n'existe pas,
lance d'abord `cout-solution` : on ne choisit pas un modèle de vente sans connaître la
structure de coûts (fixe / variable, inducteur principal) ni le coût complet par scénario.
Le test de rentabilité se fait selon `cout-solution/regles-modele-vente.md`, section 5.

## 1. Trouver la grille en vigueur
1. Liste les fichiers de `referentiel/grilles-prix/` (format `grille-AAAA-MM-JJ-vN.md`).
2. Retiens la grille dont le `statut` est `validée` et dont la `date_effet` est la plus
   récente **sans dépasser la date de validité de l'offre** à chiffrer (ou la date du jour).
   Vérifie aussi `date_fin` si elle est renseignée.
3. S'il n'existe aucune grille validée, **arrête-toi** : signale-le et produis au mieux une
   structure de chiffrage avec des `[À COMPLÉTER]`, jamais des montants.
4. Si l'offre court au-delà de la `date_fin` de la grille (contrat pluriannuel), signale-le
   et demande la règle de révision de prix à appliquer.

Cite toujours dans le livrable : `Grille : <nom du fichier>, version <vN>, date d'effet <date>`.

## 2. Choisir le modèle
Utilise [modeles-prix.md](modeles-prix.md) pour comparer les modèles au regard :
- du niveau d'incertitude du périmètre ;
- du profil de l'acheteur (`profil-client`) et de ses contraintes budgétaires ;
- de la phase (POC, projet, exploitation) ;
- du format imposé (en AO, le BPU/DPGF impose souvent le modèle : ne pas le contester dans l'offre, poser la question à l'acheteur si besoin).

- de la structure de coûts et de la métrique recommandées par `cout-solution`.

Présente **au plus deux options** avec leurs avantages et risques, et recommande-en une.

## 3. Chiffrer
- Décompose : unités d'œuvre × quantités × prix unitaire de la grille.
- Écris chaque hypothèse de quantité et sa source (compte rendu, CCTP, estimation à valider).
- Applique remises et marges **uniquement** selon les règles écrites dans la grille.
  Toute remise hors règle doit être marquée « dérogation à valider par [rôle défini dans la grille] ».
- Vérifie la marge par rapport au seuil minimal de la grille, et signale tout écart.
- Fais les calculs avec un outil (script ou tableur), pas de tête, et montre le détail.

## 4. Contrôles
- Cohérence prix / mémoire technique / planning (mêmes volumes, mêmes profils).
- AO public : le prix doit pouvoir être justifié s'il paraît anormalement bas
  (voir `reponse-ao/commande-publique.md`).
- HT / TTC, devise, durée de validité, conditions de révision et de paiement indiquées.
