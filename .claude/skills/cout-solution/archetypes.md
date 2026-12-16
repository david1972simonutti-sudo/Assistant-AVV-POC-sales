# Archétypes de solution

> Un archétype sert à **filtrer** le catalogue et à savoir **quelles questions poser**.
> Une solution réelle combine souvent plusieurs archétypes : qualifier brique par brique.
> Les « postes qui pèsent souvent le plus » sont des points d'attention issus des
> référentiels cités dans `SKILL.md`, pas des chiffres : la répartition réelle se mesure
> dans le classeur de chaque opportunité.

| Code | Archétype | Reconnaître | Postes qui pèsent souvent le plus | Risque de coût typique |
|---|---|---|---|---|
| `SaaS` | Logiciel en service (mutualisé ou instance dédiée) | Nous opérons la solution pour plusieurs clients ou pour un client sur notre plateforme | Exploitation (R-04), cloud (C-01 à C-07), support (R-01), sécurité et certifications (L-05, G-01) | Coûts mutualisés mal répartis ; client « gros consommateur » rentabilisé par les autres |
| `IA` | Solution d'IA (générative ou non) | Appels à un modèle, RAG, agents, modèle ajusté | Inférence (I-01 à I-03), évaluation (I-06), requalification (I-09), données (I-05) | Coût variable par requête non maîtrisé ; changement de version imposé par le fournisseur |
| `INT` | Projet d'intégration ou de réalisation | Livrable construit pour un client, puis transmis ou maintenu | Charge de build (P-01 à P-08), interfaces (P-04), reprise de données (P-05) | Dérive de périmètre ; inconnues sur les données et les interfaces |
| `ONP` | Solution hébergée chez le client ou sur site | Matériel, licences éditeur, hébergement physique | Matériel (H-01) et son amortissement, licences et maintenance (L-01, L-02), énergie (D-02) | Coûts fixes engagés avant la recette ; obsolescence |

`TOUS` dans le catalogue = poste à examiner quel que soit l'archétype.

## Questions de qualification

### Pour toutes les solutions (avant-vente, architecte, chef de projet)
1. Quelles sont les briques de la solution, et pour chacune : qui l'opère (nous, le client, un tiers) ?
2. Quelle est la durée du contrat et son phasage (build, run, reconduction, fin) ?
3. Quel est le niveau de service exigé (plage horaire, disponibilité, délais) ?
4. Quelles exigences de sécurité, de certification et de localisation des données s'appliquent ?
5. La réversibilité est-elle exigée, et sous quelle forme ?

### `SaaS`
1. Mutualisé ou instance dédiée ? Si mutualisé : quelle **clé de répartition** des coûts communs (utilisateurs, volume, revenu) ?
2. Quelle est l'unité qui fait croître nos coûts : utilisateurs actifs, transactions, volume stocké ?
3. Combien d'environnements hors production, allumés quand ?
4. Avons-nous des engagements de consommation chez le fournisseur cloud, et qui en porte le risque ?

### `IA`
1. Modèle par API, capacité réservée ou modèle auto-hébergé ? Quelles variantes comparer ?
2. Nombre de requêtes attendu par utilisateur et par jour, taille moyenne d'une requête **avec** les instructions, l'historique et les documents injectés : **mesuré** (POC) ou estimé ?
3. Corpus à indexer : volume, fréquence de mise à jour ?
4. Quel niveau de qualité exigé, et comment l'évaluer (jeu de test, évaluation humaine) ?
5. Niveau de risque du système au sens du règlement européen sur l'IA, données personnelles traitées ?
6. Quelle est la politique de retrait des versions du fournisseur de modèle ?

### `INT`
1. Nombre et nature des interfaces avec le SI du client ?
2. Sources, volume et qualité des données à reprendre ?
3. Stabilité du périmètre (stable, évolutif, inconnu) ?
4. Qui maintient après la mise en service : nous, le client, un tiers ?

### `ONP`
1. Qui achète le matériel et les licences : nous (revente) ou le client ?
2. Quelle métrique de licence pour chaque éditeur (utilisateur, cœur, instance) ?
3. Durée d'amortissement selon notre politique comptable (à demander à la finance) ?
4. Hébergement physique : chez le client, en colocation, chez nous ?
