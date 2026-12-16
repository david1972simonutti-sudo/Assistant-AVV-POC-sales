# Grilles de prix – règles de versionnement

## Origine des grilles
La grille est **validée par les Sales**. Sa conception (plusieurs modèles de prix qui
dégagent une marge équivalente) se fait dans un **projet séparé**. Ce dossier est
seulement le **point d'entrée** : on y dépose la grille validée produite par ce projet,
et l'assistant l'applique sans la recalculer ni la modifier.

## Nommage
`grille-AAAA-MM-JJ-vN.md` où la date est la **date d'effet** et `vN` le numéro de version.
Exemple : `grille-2027-01-01-v1.md`.

## Règles
1. **On ne modifie jamais une grille validée.** Pour changer un prix, copier le fichier,
   changer la date d'effet et la version, puis faire valider la nouvelle grille.
2. Chaque grille porte dans son en-tête : `version`, `date_effet`, `date_fin` (facultative),
   `statut` (`brouillon` ou `validée`), `validee_par` (Sales), `date_validation`, `devise`, `hors_taxes`.
3. L'assistant n'utilise qu'une grille `validée`. Une grille `brouillon` sert seulement à
   préparer une structure de chiffrage.
4. Une offre émise cite la grille utilisée. Les anciennes grilles restent dans ce dossier
   pour pouvoir justifier une offre passée.
5. Les règles de remise, de marge minimale et de dérogation sont écrites dans la grille
   elle-même, pas dans la tête de l'assistant.

## Fichiers
- `grille-2026-12-16-v0.md` : **modèle vide**, statut brouillon, à remplir par l'équipe.
