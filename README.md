# Assistant opportunités AVV → POC → AO (Claude Code)

## Installation
1. Copier tout ce dossier (y compris le dossier caché `.claude/`) dans un dossier de travail,
   par exemple `~/opportunites-clients/`.
2. Ouvrir Claude Code dans ce dossier : `CLAUDE.md` et `.claude/` sont chargés automatiquement.
3. Remplir la grille `referentiel/grilles-prix/grille-2026-12-16-v0.md`, puis la renommer
   avec sa date d'effet réelle et passer son statut à `validée`.
4. Faire valider `.claude/skills/profil-client/profils.md` par l'équipe.
5. Remplir à la main `referentiel/couts-unitaires/couts-unitaires-2026-12-16-v0.csv`
   (valeur, source, date), puis le faire valider. Le classeur TCO d'une opportunité se
   génère avec `.claude/skills/cout-solution/scripts/generer_classeur_tco.py` (Python 3 + openpyxl).

## Utilisation
| Commande | Effet |
|---|---|
| *(automatique)* | En début de session, l'assistant demande votre profil interne, l'opportunité et l'objectif, puis pose les questions adaptées pour compléter les données du modèle économique |
| `/cadrage-echange` | Relance le cadrage, ou fait le point « que manque-t-il pour le modèle économique ? » |
| `/nouvelle-opportunite 2027-ACME-DATA ACME` | Crée le dossier depuis `opportunites/_modele/` |
| `/go-no-go 2027-ACME-DATA` | Fiche de décision argumentée |
| `/passer-en-poc 2027-ACME-DATA` | Contrôle la sortie d'AVV et démarre le cadrage du POC |
| `/passer-en-ao 2027-ACME-DATA` | Récupère les acquis et lance l'analyse du DCE |
| `/cout-solution 2027-ACME-DATA` | Coût complet de la solution, variantes, modèle de vente recommandé |

Les skills `avv`, `poc`, `reponse-ao`, `profil-client` et `modele-economique` se chargent
d'eux-mêmes selon la demande, ou à la main avec `/avv`, `/poc`, etc.
Les agents `relecteur-conformite-ao` et `avocat-du-client` se lancent en demandant
« fais relire par l'avocat du client ».

## Arborescence
```
CLAUDE.md                     règles communes et process
.claude/
  skills/                     un dossier par skill (SKILL.md + trames)
    avv/ poc/ reponse-ao/     les 3 phases
    cadrage-echange/          qui me parle + collecte des données du modèle économique
    profil-client/            adaptation au lecteur (côté client)
    cout-solution/            coût complet par solution, variantes, règles vers le modèle de vente
    modele-economique/        choix du modèle et chiffrage
    nouvelle-opportunite/ go-no-go/ passer-en-poc/ passer-en-ao/   commandes
  agents/                     relecteurs
referentiel/grilles-prix/     grilles de prix (vente) datées et versionnées
referentiel/couts-unitaires/  tableau des coûts moyens unitaires (revient), rempli à la main
opportunites/_modele/         modèle de dossier d'opportunité
```

## Choix de conception
- **Un seul `.claude`** pour les trois phases : l'état de chaque opportunité vit dans son
  dossier (`opportunite.md` + journal), ce qui assure la continuité AVV → POC → AO.
- **Commandes écrites comme des skills** (`disable-model-invocation: true`) : la documentation
  de Claude Code indique que `.claude/commands/` a été fusionné dans les skills et recommande
  les skills pour les nouveaux développements. On tape toujours `/go-no-go`.
- Références : [skills](https://code.claude.com/docs/en/skills),
  [subagents](https://code.claude.com/docs/en/sub-agents),
  [bonnes pratiques](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices).

## Limites connues
- Les trames (découverte, proposition, mémoire technique) et les profils sont des bases
  génériques, à remplacer par vos propres trames dès qu'elles existent.
- `reponse-ao/commande-publique.md` donne des repères vérifiés le 2026-12-16, pas un avis
  juridique. Les seuils ne sont volontairement pas recopiés : ils changent.
