---
name: avv
description: Conduit la phase d'avant-vente (AVV) d'une opportunité – découverte du besoin, qualification, proposition de solution et de modèle économique. À utiliser quand l'utilisateur prépare un rendez-vous client, analyse un compte rendu de découverte, ou rédige une proposition commerciale et technique hors appel d'offres.
when_to_use: Exemples de demandes – préparer un rendez-vous client ; compte rendu de découverte ; rédiger une proposition ; qualifier le besoin ; avant-vente
---

# Phase AVV (avant-vente)

## Préalable
1. Lis `opportunites/<code>/opportunite.md`. Si la phase n'est pas « AVV », signale-le.
2. Vérifie que les profils des interlocuteurs sont renseignés. Sinon, invoque `profil-client`.

## Étape 1 – Préparer la découverte
Produis une trame d'entretien adaptée aux profils présents, à partir de
[trame-decouverte.md](trame-decouverte.md). Ne pose que les questions dont la réponse
manque dans `opportunite.md`.

## Étape 2 – Analyser un compte rendu
Quand l'utilisateur fournit des notes ou un compte rendu :
1. Extrais les **faits** (avec qui les a dits), les **besoins**, les **contraintes**,
   le **budget annoncé**, le **calendrier**, les **critères de décision** et les **objections**.
2. Classe chaque élément : fait / hypothèse / interprétation.
3. Liste les **trous** : ce qu'on ne sait pas et qui bloque la proposition.
4. Mets à jour `opportunite.md` et le journal.

Sois critique : si le besoin exprimé ne correspond pas à l'enjeu métier, dis-le.

## Étape 3 – Proposition
Structure de la proposition : voir [trame-proposition.md](trame-proposition.md).
- Le chiffrage passe obligatoirement par le skill `modele-economique`.
- La rédaction de chaque partie est adaptée au profil du lecteur via `profil-client`.
- Si le client est un **acheteur public**, rappelle que la proposition d'AVV ne remplace
  pas une procédure de mise en concurrence et que les échanges préalables relèvent du
  sourcing (art. R2111-1 du Code de la commande publique) : ils ne doivent pas fausser
  la concurrence. Voir aussi l'avertissement du skill `poc`.

## Sortie
- Livrable dans `opportunites/<code>/livrables/avv/`.
- Liste des questions ouvertes pour le client.
- Recommandation : poursuivre en POC, passer directement à une offre, ou arrêter, avec la justification.
