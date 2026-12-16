# Coûts unitaires – règles de versionnement

## Rôle
Ce dossier contient le **tableau des coûts moyens unitaires**, **rempli à la main** par
l'équipe, que le skill `cout-solution` utilise pour calculer le coût complet d'une
solution : coûts journaliers chargés (CJM) par profil interne, coûts d'achat de
sous-traitance, tarifs des fournisseurs (cloud, modèles d'IA). Aucune valeur n'est
pré-remplie : une valeur sans source reste vide. Ce sont des **coûts**, pas des prix : les prix de vente sont
dans `referentiel/grilles-prix/`.

## Qui valide
**[À CONFIRMER]** : la finance (contrôle de gestion) est le valideur habituel des CJM,
mais ce profil ne fait pas partie des profils internes de l'assistant. Indiquer ici le
rôle qui valide, et le reporter dans l'en-tête `validee_par`.

## Nommage et format
`couts-unitaires-AAAA-MM-JJ-vN.csv` (date d'effet, version). Séparateur `;`.
Les lignes d'en-tête commençant par `#` portent : `version`, `date_effet`, `statut`
(`brouillon` ou `validée`), `validee_par`, `date_validation`, `devise`, `hors_taxes`.

## Règles
1. On ne modifie jamais un fichier validé : on en crée un nouveau (nouvelle date d'effet,
   nouvelle version).
2. Le classeur d'une opportunité cite le fichier utilisé ; les anciens fichiers restent
   pour justifier un chiffrage passé.
3. **Le CJM doit dire ce qu'il contient** (salaire chargé seul, ou avec frais de structure)
   dans la colonne `remarques` : c'est ce qui évite de compter deux fois les frais de
   structure (poste X-03).
4. **Chaque valeur a une source et une date** : colonnes `type_source` (Donnée interne,
   Tarif public, Contrat ou devis), `source` (document ou URL), `date_releve`.
5. **Tarifs des fournisseurs : pas de moyenne entre fournisseurs.** Une ligne par offre
   réellement utilisée (fournisseur, région, modèle ou type d'instance dans
   `fournisseur_offre`). Ces tarifs changent souvent : vérifier la date de relevé avant
   chaque chiffrage, et ajouter des lignes au besoin (code libre, ex. `IA-TOK-IN-2`).
6. Le fichier s'ouvre dans Excel ou LibreOffice (UTF-8, séparateur `;`). Garder les
   colonnes et les lignes `#` d'en-tête telles quelles.

## Fichiers
- `couts-unitaires-2026-12-16-v0.csv` : **modèle vide**, statut brouillon.
