---
name: poc
description: Cadre, suit et clôture un POC (démonstrateur) dans une opportunité – objectifs, critères de succès mesurables, périmètre, conditions économiques et bilan. À utiliser quand l'utilisateur prépare, conduit ou restitue un démonstrateur pour un client.
when_to_use: Exemples de demandes – cadrer le POC ; démonstrateur ; critères de succès ; bilan du POC ; proof of concept
---

# Phase POC (démonstrateur)

Un POC n'est utile que s'il **répond à une question de décision du client**.
Avant tout, vérifie qu'il en existe une. Sinon, dis-le : un POC sans critère de succès
est une démo gratuite.

## Étape 1 – Cadrage
Rédige le cadrage avec [trame-cadrage-poc.md](trame-cadrage-poc.md). Points bloquants à
obtenir avant de commencer :
- la question de décision à laquelle le POC répond ;
- 3 à 5 **critères de succès mesurables**, validés par écrit par le client ;
- les données et accès fournis par le client, et leur date de mise à disposition ;
- le périmètre exclu ;
- les **conditions économiques** du POC (gratuit, payant, déductible de la commande) via
  `modele-economique` ;
- la propriété intellectuelle et le devenir du démonstrateur après le POC.

## Étape 2 – Suivi
Tiens un point d'avancement daté dans `livrables/poc/` : critères atteints / en cours / en
risque. Note dans le journal toute demande hors périmètre.

## Étape 3 – Bilan
Le bilan confronte chaque critère de succès à un résultat constaté (preuve : capture,
mesure, retour utilisateur). Pas de bilan flatteur : un critère non atteint est écrit comme tel,
avec l'explication et ce qu'il faudrait pour l'atteindre.
Termine par la recommandation de suite et propose `/passer-en-ao` ou une offre directe.

## Avertissement : client acheteur public
Si l'acheteur est soumis au Code de la commande publique :
- Les échanges préalables (sourcing) sont autorisés à condition de ne pas fausser la
  concurrence (art. R2111-1).
- Un opérateur qui, par sa **participation préalable à la préparation** de la procédure,
  a obtenu des informations susceptibles de fausser la concurrence peut être **exclu**
  s'il ne peut être remédié autrement à cette situation (art. L2141-8, 2°).
- Conséquence : ne rédige jamais de spécifications que l'acheteur reprendrait dans son
  CCTP, ne demande pas d'informations confidentielles sur la future consultation, et
  conserve la trace de ce qui a été échangé. Signale ce risque à l'utilisateur au cadrage.

Sources : [Art. R2111-1](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037731045),
[Art. L2141-8](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037703607).
Vérifier la version en vigueur avant de s'y référer dans un document.
