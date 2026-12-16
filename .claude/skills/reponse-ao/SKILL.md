---
name: reponse-ao
description: Prépare la réponse à un appel d'offres public (commande publique française) ou privé – analyse du dossier de consultation, matrice de conformité, mémoire technique, offre financière, liste des pièces et planning de remise. À utiliser dès que l'utilisateur reçoit un DCE, un RC, un CCTP, un cahier des charges ou un RFP.
when_to_use: Exemples de demandes – appel d'offres ; AO ; DCE ; RC ; CCTP ; CCAP ; BPU ; DPGF ; mémoire technique ; RFP ; cahier des charges
---

# Phase AO (réponse à appel d'offres)

## Étape 0 – Public ou privé ?
Lis `opportunite.md`. Si le type d'acheteur n'est pas renseigné, demande-le.
- **Public** (soumis au Code de la commande publique) : applique aussi
  [commande-publique.md](commande-publique.md).
- **Privé** : les règles sont celles du cahier des charges et du droit commun des
  contrats. Les termes RC/CCTP peuvent être absents : repère leurs équivalents
  (règles de réponse, exigences, conditions contractuelles, grille d'évaluation).

## Étape 1 – Analyse du dossier (avant d'écrire une ligne)
Avec les documents déposés dans `sources/` :
1. **Règles du jeu** : date et heure limites, mode de dépôt, format, langue, lots,
   variantes autorisées ou non, visite ou questions possibles et leur date limite.
2. **Critères d'attribution et pondération** : copie-les tels quels.
3. **Pièces exigées** : candidature et offre, avec leur format imposé (cadre de réponse,
   BPU/DPGF…).
4. **Exigences** : extrais chaque exigence du cahier des charges dans la matrice de
   conformité ([matrice-conformite.md](matrice-conformite.md)), avec sa référence exacte.
5. **Points d'attention** : clauses contractuelles à risque (pénalités, responsabilité,
   propriété intellectuelle, réversibilité), incohérences entre pièces, ambiguïtés.
   Propose les **questions à poser à l'acheteur** avant la date limite.

Rends cette analyse et une recommandation go/no-go (voir `/go-no-go`) avant de rédiger.

## Étape 2 – Rédaction
- Le plan du mémoire technique suit **l'ordre des critères et sous-critères** du RC, ou le
  cadre de réponse imposé s'il existe. À défaut : [trame-memoire-technique.md](trame-memoire-technique.md).
- Chaque exigence de la matrice pointe vers le paragraphe qui y répond.
- Réutilise les apports de l'AVV et du POC (bilan, critères atteints) **comme preuves**,
  sans divulguer d'information confidentielle d'un autre client.
- Adapte la rédaction aux évaluateurs (`profil-client`) : en AO public, l'évaluateur note
  souvent avec une grille ; facilite-lui la notation (titres repris du RC, réponses explicites).

## Étape 3 – Offre financière
Via `modele-economique`, en respectant **strictement** le format imposé (BPU, DPGF, DQE,
grille privée). Aucune ligne modifiée, ajoutée ou supprimée dans un cadre imposé.
Vérifie la cohérence entre le prix et le mémoire (mêmes volumes, mêmes profils).

## Étape 4 – Contrôle avant dépôt
1. Lancer l'agent `relecteur-conformite-ao`.
2. Lancer l'agent `avocat-du-client`.
3. Checklist des pièces, signatures, formats et nommage.
4. Rappeler à l'utilisateur de déposer **en avance** : un dépôt hors délai n'est pas
   rattrapable.

## Ce que tu ne fais pas
- Tu ne signes ni ne déposes rien.
- Tu n'affirmes pas une certification, une référence ou un effectif non fournis par l'utilisateur.
