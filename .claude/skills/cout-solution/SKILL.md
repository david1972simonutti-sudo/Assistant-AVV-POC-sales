---
name: cout-solution
description: Méthode de référence pour établir, solution par solution, le coût complet (TCO) d'une opportunité – qualifier la solution, recenser ses postes de coûts et leurs inducteurs, les quantifier en scénarios, comparer les variantes de solution, puis en déduire le modèle de vente le plus simple pour le client et le plus rentable pour nous. À utiliser avant tout chiffrage, dès que la solution envisagée est connue (fin d'AVV, cadrage de POC, AO).
when_to_use: Exemples de demandes – coût de la solution ; TCO ; coût complet ; inducteurs de coûts ; coût du run ; combien ça nous coûte ; quelle architecture est la moins chère ; quel modèle de vente choisir ; valorisation ; rentabilité de l'offre
argument-hint: "[code-opportunite]"
---

# Coût de la solution et choix du modèle de vente

> **Principe.** Chaque solution est différente : il n'existe pas de liste de coûts toute
> faite. Ce skill applique une **méthode** identique à chaque opportunité. Le catalogue
> [postes-de-couts.csv](postes-de-couts.csv) n'est qu'un **point de départ** à filtrer,
> compléter et justifier.
>
> **Coût ≠ prix.** Ce skill établit ce que la solution **nous coûte** (coût de revient).
> Le prix de vente vient de la grille validée par les Sales (skill `modele-economique`).
> Un coût journalier chargé (CJM) n'est jamais un prix journalier de vente (TJM).

Règles héritées de `CLAUDE.md` : aucun chiffre inventé, aucun fait client inventé. Chaque
valeur porte une source et un statut (`Confirmée (source)`, `Hypothèse`, `Manquante`).
Une valeur manquante s'écrit `[À COMPLÉTER : …]`.

## Étape 0 – Prérequis
1. Lis `opportunites/<code>/opportunite.md` (sections « Solution envisagée » et « Données
   d'entrée du modèle économique ») et le journal.
2. Si la solution n'est pas décrite au moins en briques (composants, hébergement, IA ou
   non, interfaces), **arrête-toi** : demande à l'architecte ou à l'avant-vente de la
   décrire. On ne chiffre pas une solution inconnue.
3. Vérifie qu'un référentiel de coûts unitaires `validé` existe dans
   `referentiel/couts-unitaires/` (voir son README). Sinon, la méthode peut être déroulée
   jusqu'à l'étape 3, mais aucun montant ne sera calculé.

## Étape 1 – Qualifier la solution
Classe la solution selon un ou plusieurs **archétypes** de [archetypes.md](archetypes.md)
(SaaS mutualisé, SaaS dédié, solution d'IA, projet d'intégration, solution hébergée ou sur
site). Une solution est souvent **mixte** : liste chaque brique et son archétype.

Pour chaque archétype retenu, pose les **questions de qualification** d'`archetypes.md`
au profil interne qui peut y répondre (voir `cadrage-echange`). Ces réponses décident
des postes de coûts qui comptent.

## Étape 2 – Recenser les postes de coûts
1. Filtre le catalogue sur les archétypes retenus (colonne `solutions`, `TOUS` inclus).
2. Pour **chaque brique** de la solution, passe en revue les postes filtrés et décide :
   `Retenu`, `Exclu (motif)` ou `Porté par le client (preuve)`. Un poste exclu sans motif
   est une erreur.
3. **Ajoute les postes propres à la solution** que le catalogue n'a pas (ex. une API
   tierce payante à l'appel, une certification sectorielle). Donne-leur un identifiant
   `S-nn` et les mêmes attributs que le catalogue.
4. Pour chaque poste retenu, renseigne : inducteur, unité, nature (fixe / variable /
   semi-variable), fréquence (ponctuel / récurrent / à l'usage), phase (build / run /
   fin de vie / transverse), qui fournit la valeur, qui la valide.
5. **Contrôle anti-double comptage** : frais de structure inclus ou non dans le CJM ?
   Provision pour risque déjà dans la grille ? Déplacements déjà réglés par la grille ?
   Note la réponse.

## Étape 3 – Quantifier les inducteurs
1. Pour chaque inducteur, collecte la valeur auprès du bon profil (utilisateurs, volumes,
   interfaces, SLA, durée…). Réutilise les données C1 à C3, D1 à D3, E1 et H1 de la fiche.
2. Construis **trois scénarios de volume** : bas, central, haut. Chaque valeur cite sa
   source ; un scénario n'est jamais inventé : s'il manque une borne, demande-la.
3. Pour une solution d'IA, les volumes de tokens se **mesurent pendant le POC** : tant
   qu'ils ne sont pas mesurés, ils restent des hypothèses et le signaler dans l'offre.

## Étape 4 – Calculer le coût complet
1. Génère le classeur de l'opportunité avec le script, puis remplis-le :
   ```bash
   python .claude/skills/cout-solution/scripts/generer_classeur_tco.py \
     --opportunite <code> --archetypes SaaS,IA --annees 3 \
     --sortie opportunites/<code>/livrables/<phase>/tco-<code>.xlsx
   ```
   (Codes d'archétype : voir `archetypes.md`.) Les coûts unitaires viennent du
   référentiel `referentiel/couts-unitaires/` en vigueur ou d'une saisie explicite
   d'un profil interne, avec sa source.
2. Le classeur calcule, pour chaque scénario : coût build, coût run par année, coût de
   fin de vie, coût total sur la durée, part fixe et part variable, et le **coût par
   unité de l'inducteur principal** (ex. coût par utilisateur et par mois).
3. Ne calcule rien de tête : les totaux sont des formules du classeur.

## Étape 5 – Choisir la meilleure solution
Si plusieurs variantes techniques sont possibles (API de modèle ou modèle auto-hébergé,
SaaS mutualisé ou instance dédiée, achat de licences ou abonnement…), calcule le coût
complet de **chaque variante** sur les **trois scénarios**. Recommande celle qui :
1. couvre le besoin et les exigences (le document du client prime) ;
2. a le coût complet le plus bas **dans le scénario central** ;
3. **et** ne devient pas la plus chère dans le scénario haut (sinon, signale le point de
   bascule : « au-delà de N utilisateurs, la variante B devient moins chère ») ;
4. engage le moins de coûts fixes non récupérables (engagements, matériel, réservations).
Présente au plus deux variantes, avec le point de bascule s'il existe.

## Étape 6 – En déduire le modèle de vente
Applique les règles de [regles-modele-vente.md](regles-modele-vente.md) : elles relient la
**structure de coûts** (fixe / variable, ponctuel / récurrent, inducteur principal) à la
**métrique de prix** et au **modèle** (forfait, abonnement, usage, mixte), en cherchant :
- la **simplicité pour le client** : une métrique qu'il comprend et maîtrise, au plus deux
  composantes de prix ;
- la **rentabilité pour nous** : une marge qui reste au-dessus du seuil de la grille dans
  le scénario bas, et la meilleure marge attendue dans le scénario central.

Puis passe la main au skill `modele-economique` pour le chiffrage avec la grille validée.
Ce skill ne fixe **aucun prix** : il recommande une structure et une métrique.

## Étape 7 – Livrer et tracer
1. Rédige `opportunites/<code>/livrables/<phase>/cout-solution.md` avec la
   [trame](trame-cout-solution.md) : synthèse en deux minutes, archétypes, postes retenus
   et exclus, inducteurs et scénarios, coût complet, variantes, modèle recommandé,
   hypothèses et risques, valeurs à compléter.
2. Mets à jour la section « Coût de la solution » d'`opportunite.md` et ajoute une ligne
   datée au journal (archétypes retenus, variante recommandée, modèle recommandé).
3. Ce document est **interne** : il ne part jamais tel quel chez le client.

## Sources de la méthode
Vérifiées le 2026-12-16. Revérifier les versions avant toute mise à jour du catalogue.
- FinOps Foundation, spécification **FOCUS 1.5** (ratifiée le 2026-12-03) : catégories
  de charge (Usage, Purchase, Tax, Credit, Adjustment) et fréquences (One-Time,
  Recurring, Usage-Based), facturation des modèles d'IA (sens des tokens, cache).
  https://www.finops.org/insights/introducing-focus-1-5/ – https://focus.finops.org/
- FinOps Foundation, **FinOps for AI** (mise à jour du 2026-12-02) : inducteurs de coûts
  de l'IA (tokens, capacité réservée, GPU, données, réentraînement).
  https://www.finops.org/insights/finops-for-ai-overview/
- TBM Council, **TBM Taxonomy 5.0.1** (2025-07-18) : familles de coûts (cost pools)
  Staffing, Outside Services, Cloud Services, Hardware, Software & SaaS, Data Center
  Facilities, Telecom, Misc Costs. https://www.tbmcouncil.org/taxonomy
- AXELOS / PeopleCert, **ITIL 4**, pratique *Service Financial Management* : budgétisation,
  comptabilité et refacturation des services (référence de principe, document payant).
