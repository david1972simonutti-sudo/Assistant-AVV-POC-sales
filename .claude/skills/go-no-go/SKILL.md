---
name: go-no-go
description: Produit une fiche de décision go / no-go argumentée pour une opportunité, à l'entrée en AVV ou à la réception d'un appel d'offres.
argument-hint: "[code-opportunite]"
disable-model-invocation: true
---

# Go / no-go : $ARGUMENTS

Lis `opportunites/<code>/opportunite.md`, le journal et, s'il y a un AO, les documents de `sources/`.

Évalue chaque critère : **Favorable / Défavorable / Inconnu**, avec la justification et la
source. Un critère « Inconnu » est une question à poser, pas un « Favorable ».

| Critère | Question |
|---|---|
| Besoin | Le besoin est-il réel, compris et financé ? |
| Adéquation | Notre offre y répond-elle sans développement spécifique majeur ? |
| Relation | Connaît-on les décideurs ? Avons-nous un appui chez le client ? |
| Concurrence | Qui est en face ? Le cahier des charges est-il orienté vers un concurrent ? |
| Capacité | Avons-nous les équipes disponibles aux dates prévues ? |
| Économie | Le budget est-il compatible avec la grille et la marge minimale ? |
| Risques | Contractuels, techniques, de réputation |
| Délai de réponse | (AO) Le temps restant permet-il une réponse de qualité ? |
| Exigences éliminatoires | (AO) Certifications, références, chiffre d'affaires minimal : les remplit-on ? |

Sortie :
- Recommandation **Go / Go sous conditions / No-go**, en 3 phrases maximum.
- Les conditions ou questions bloquantes.
- La décision reste à l'utilisateur : n'inscris « Go » au journal qu'après sa confirmation explicite.
