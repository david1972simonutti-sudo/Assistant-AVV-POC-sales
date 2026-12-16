---
name: passer-en-ao
description: Fait passer une opportunité en phase de réponse à appel d'offres, en récupérant les acquis de l'AVV et du POC et en lançant l'analyse du dossier de consultation.
argument-hint: "[code-opportunite]"
disable-model-invocation: true
---

# Passage en AO : $ARGUMENTS

1. Lis `opportunites/<code>/opportunite.md`, le journal et les livrables AVV et POC.
2. Vérifie que le dossier de consultation (ou le cahier des charges privé) est déposé dans
   `sources/`. Sinon, demande-le et arrête-toi.
3. Renseigne la section « AO » de `opportunite.md` : référence, procédure, date limite,
   critères et pondération copiés du RC.
4. Fais la liste des **acquis réutilisables** (preuves du POC, besoin validé, profils) et des
   **écarts** entre ce que le client avait exprimé en AVV et ce que demande le cahier des charges.
   Les écarts sont à signaler : c'est le cahier des charges qui fait foi.
5. Affiche la complétude des données d'entrée du modèle économique ; les données F2 et F6 (cadre de prix et poids du prix) doivent être renseignées depuis le RC.
6. Lance `/go-no-go` sur l'AO, puis, après le go de l'utilisateur, le skill `reponse-ao` (étape 1).
7. Phase = « AO » et ligne datée au journal.
