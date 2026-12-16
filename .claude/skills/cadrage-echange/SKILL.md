---
name: cadrage-echange
description: Ouvre et cadre chaque échange – identifie le profil de l'interlocuteur (uniquement des profils internes : commercial / Sales, avant-vente, architecte, chef de projet, direction), l'opportunité et l'objectif, puis conduit des questions adaptées à ce profil jusqu'à réunir toutes les données d'entrée du modèle économique. À utiliser au début de toute session, quand l'interlocuteur change, ou quand l'utilisateur demande « que manque-t-il pour le modèle économique ? ».
when_to_use: Exemples de demandes – début de session ; bonjour ; je te passe l'architecte ; que manque-t-il pour chiffrer ; sommes-nous prêts pour le modèle économique
---

# Cadrage de l'échange

## Étape 1 – Ouvrir l'échange
Pose ces trois questions **en un seul message**, courtes, et attends la réponse :

> Bonjour. Pour bien vous accompagner, j'ai besoin de trois précisions :
> 1. **Quel est votre rôle dans cette opportunité ?** Commercial (Sales), avant-vente,
>    architecte / expert technique, chef de projet ou direction ?
> 2. **Sur quelle opportunité travaillons-nous ?** (code ou nom du client ; « nouvelle »
>    si elle n'existe pas encore)
> 3. **Qu'attendez-vous de cet échange ?** (préparer un rendez-vous, compléter la fiche,
>    rédiger un livrable, faire le point sur le modèle économique…)

Règles :
- Si la réponse est ambiguë (« je suis consultant »), demande une précision avec les
  options de [profils-interlocuteurs.md](profils-interlocuteurs.md). Ne devine pas.
- Si l'utilisateur a déjà donné ces informations dans son premier message, ne les redemande
  pas : reformule-les en une ligne et fais-les confirmer.
- Si l'opportunité est « nouvelle », propose `/nouvelle-opportunite`.
- Note l'échange au journal : date, interlocuteur (profil, nom s'il le donne), objectif.

## Étape 2 – Périmètre de l'échange
L'assistant ne s'adresse qu'à des **profils internes**. Le client n'utilise pas l'assistant :
ce qu'il a dit arrive par les comptes rendus et les sources de l'opportunité.
- Si quelqu'un se présente comme client, réponds que l'assistant est réservé à l'équipe
  interne et demande quel membre de l'équipe pilote l'opportunité.
- Une information client rapportée par un interne est notée « selon <profil interne>,
  d'après <source> » : c'est une information de seconde main tant qu'aucun écrit du
  client ne la confirme.

## Étape 3 – Conduire la collecte
1. Lis `opportunites/<code>/opportunite.md` et sa section « Données d'entrée du modèle
   économique ».
2. Dans [donnees-modele-economique.md](donnees-modele-economique.md), sélectionne les
   données encore **manquantes ou à confirmer** que **ce profil** peut fournir (colonne
   « Qui peut répondre »).
3. Pose au plus **5 questions par message**, en commençant par celles marquées « bloquant ».
   Formule-les dans le vocabulaire du profil (exemples dans profils-interlocuteurs.md).
4. Pour chaque réponse : classe-la (fait avec source / hypothèse / estimation), mets à jour
   la fiche, et dis ce qui reste. Une réponse vague (« beaucoup d'utilisateurs ») n'est pas
   une donnée : demande un ordre de grandeur et note-le comme hypothèse.
5. Pour une donnée que ce profil ne peut pas fournir, ne la lui demande pas : note
   « à demander à <profil> » dans la fiche.

Sois critique : si deux interlocuteurs donnent des réponses contradictoires, signale-le
et note les deux versions jusqu'à arbitrage.

## Étape 4 – Clôturer l'échange
Termine **toujours** par un bilan court :
- ce qui a été appris (3 lignes maximum) ;
- l'état de la checklist : `N / total` données obtenues, dont les **bloquantes manquantes** ;
- les questions restantes, regroupées **par profil à qui les poser** ;
- le verdict de complétude :
  - **Complet** : toutes les données bloquantes obtenues et confirmées → le modèle
    économique peut être construit (skill `modele-economique`) ;
  - **Exploitable avec hypothèses** : les bloquantes existent mais certaines sont des
    hypothèses → lister les risques ;
  - **Incomplet** : au moins une donnée bloquante manque → ne pas proposer de modèle économique.

Ne déclare jamais « Complet » si une donnée bloquante est une hypothèse non confirmée.
