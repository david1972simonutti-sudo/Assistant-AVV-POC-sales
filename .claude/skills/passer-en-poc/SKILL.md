---
name: passer-en-poc
description: Vérifie que l'opportunité est prête à passer de l'AVV au POC, puis bascule la phase et initialise le cadrage du POC.
argument-hint: "[code-opportunite]"
disable-model-invocation: true
---

# Passage en POC : $ARGUMENTS

1. Lis `opportunites/<code>/opportunite.md` et le journal.
2. Contrôle la porte de sortie de l'AVV. Pour chaque point, indique OK / manquant :
   - besoin et enjeu métier validés par le client ;
   - question de décision à laquelle le POC répondra ;
   - interlocuteurs et profils identifiés, dont le décideur ;
   - conditions économiques du POC envisagées (gratuit, payant, déductible) ;
   - complétude des données d'entrée du modèle économique (affiche le score et les données bloquantes manquantes) ;
   - si acheteur public : risque L2141-8 signalé à l'utilisateur (voir skill `poc`).
3. S'il manque un point, liste-le et demande à l'utilisateur s'il veut passer quand même.
   S'il passe outre, note-le comme décision au journal avec le risque.
4. Sinon, ou après accord : phase = « POC », ligne au journal, puis lance le skill `poc`
   pour rédiger le cadrage dans `livrables/poc/`.
