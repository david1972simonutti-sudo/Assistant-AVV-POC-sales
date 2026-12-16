---
name: nouvelle-opportunite
description: Crée le dossier d'une nouvelle opportunité à partir du modèle et remplit la fiche initiale avec l'utilisateur.
argument-hint: "[code-opportunite] [client]"
disable-model-invocation: true
---

# Nouvelle opportunité : $ARGUMENTS

1. Déduis le code d'opportunité des arguments. S'il manque, propose un code au format
   `AAAA-CLIENT-OBJET` et demande validation.
2. Vérifie que `opportunites/<code>/` n'existe pas déjà. S'il existe, arrête-toi et signale-le.
3. Copie `opportunites/_modele/` vers `opportunites/<code>/`.
4. Pose les questions nécessaires pour remplir la section « Identité » de `opportunite.md`,
   en particulier : client, type d'acheteur (privé ou public, et lequel), interlocuteurs
   connus et origine de l'opportunité. Pose-les en une seule fois.
5. Mets la phase à « Qualification » et ajoute la ligne d'ouverture datée au journal.
6. Propose de lancer `/go-no-go`.
