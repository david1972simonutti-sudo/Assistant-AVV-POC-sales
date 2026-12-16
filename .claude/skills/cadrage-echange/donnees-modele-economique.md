# Données d'entrée du modèle économique – checklist

> Objectif : réunir **toutes** les informations qui permettent de choisir et de construire
> le modèle économique le plus performant (forfait, régie, abonnement, à l'usage, mixte).
> Cette checklist ne valorise rien : la valorisation se fait plus tard avec la grille
> validée par les Sales.
>
> **Bloquant** = sans cette donnée, on ne peut pas choisir le modèle de façon fiable.
> Statut de chaque donnée dans la fiche : `Manquante` / `Hypothèse` / `Confirmée (source)`.

## A. Besoin et valeur
| ID | Donnée | Pourquoi elle compte pour le modèle | Bloquant | Qui peut répondre |
|---|---|---|---|---|
| A1 | Problème et objectif métier, en une phrase | Ce que le client paie vraiment | Oui | Commercial, Avant-vente |
| A2 | Gains attendus chiffrés ou ordre de grandeur (temps, coûts, revenus, risques évités) | Permet un prix fondé sur la valeur et justifie l'investissement | Oui | Avant-vente, Commercial |
| A3 | Indicateurs de succès mesurables | Base d'un modèle avec part variable ou d'engagement de résultat | Non | Avant-vente |
| A4 | Coût de l'inaction / urgence | Pouvoir de négociation, calendrier | Non | Commercial |

## B. Périmètre et incertitude
| ID | Donnée | Pourquoi | Bloquant | Qui |
|---|---|---|---|---|
| B1 | Périmètre inclus / exclu | Forfait impossible sans périmètre clair | Oui | Avant-vente |
| B2 | Niveau de stabilité du périmètre (stable / évolutif / inconnu) | Oriente forfait vs régie | Oui | Avant-vente, Architecte |
| B3 | Inconnues techniques majeures | Provision pour risque, phase d'étude séparée | Oui | Architecte |
| B4 | Dépendances au client (données, accès, disponibilités) | Risque de dérive non maîtrisée | Non | Avant-vente, Chef de projet |

## C. Volumes et unités d'œuvre
| ID | Donnée | Pourquoi | Bloquant | Qui |
|---|---|---|---|---|
| C1 | Unité qui porte la valeur ou le coût (utilisateur, site, transaction, Go, ticket…) | Condition d'un modèle à l'usage ou par unité | Oui | Avant-vente, Architecte |
| C2 | Volumes de départ et projection sur la durée | Dimensionnement, paliers | Oui | Avant-vente, Commercial |
| C3 | Variabilité (saisonnalité, pics, incertitude sur la croissance) | Usage vs abonnement, plafonds | Non | Avant-vente, Architecte |

## D. Coûts et charge internes
> Le détail poste par poste se collecte avec le skill `cout-solution` (catalogue des postes
> et inducteurs, questions par archétype de solution).
| ID | Donnée | Pourquoi | Bloquant | Qui |
|---|---|---|---|---|
| D1 | Charge estimée par profil et par phase | Base de tout modèle | Oui | Chef de projet |
| D2 | Coûts externes : sous-traitance, licences tierces, infrastructure, cloud | Coûts récurrents à répercuter | Oui | Architecte, Chef de projet |
| D3 | Coût du run (support, maintenance, exploitation) et sa durée | Abonnement ou forfait de run | Oui si run inclus | Chef de projet, Architecte |
| D4 | Investissement accepté (POC gratuit, développement mutualisable) | Amortissement sur plusieurs clients | Non | Direction |

## E. Temps
| ID | Donnée | Pourquoi | Bloquant | Qui |
|---|---|---|---|---|
| E1 | Durée du contrat et phasage (build, run, reconduction) | Modèle mixte, révision de prix | Oui | Commercial, Chef de projet |
| E2 | Date de démarrage souhaitée et contraintes de calendrier | Capacité, coût de l'urgence | Non | Commercial |

## F. Achat et contraintes du client
| ID | Donnée | Pourquoi | Bloquant | Qui |
|---|---|---|---|---|
| F1 | Mode d'achat : gré à gré, consultation privée, marché public (procédure) | En AO, le cadre de prix est souvent imposé | Oui | Commercial |
| F2 | Cadre de prix imposé (BPU, DPGF, grille du client) | Le modèle doit s'y conformer | Oui si AO | Commercial, Avant-vente |
| F3 | Budget annoncé ou enveloppe, et nature (investissement ou fonctionnement) | Investissement → forfait, fonctionnement → abonnement | Oui | Commercial |
| F4 | Cycle budgétaire et calendrier de décision | Étalement, phasage du paiement | Non | Commercial |
| F5 | Préférence de risque du client (prix ferme, maîtrise du budget, flexibilité) | Le bon modèle est celui que le client peut accepter | Oui | Commercial, Direction |
| F6 | Poids du prix dans la décision (pondération en AO) | Arbitrage prix / valeur | Oui si AO | Commercial |
| F7 | Conditions de paiement, pénalités, garanties exigées | Coût du risque et de la trésorerie | Non | Commercial |

## G. Marché et concurrence
| ID | Donnée | Pourquoi | Bloquant | Qui |
|---|---|---|---|---|
| G1 | Concurrents présents et leur modèle de prix connu | Se différencier par le modèle, pas seulement le prix | Non | Commercial |
| G2 | Prix de référence connus (marché précédent, attributions publiées) | Ancrage. En public, avis d'attribution consultables | Non | Commercial |

## H. Engagements et risques
| ID | Donnée | Pourquoi | Bloquant | Qui |
|---|---|---|---|---|
| H1 | Niveaux de service exigés | Coût du run, pénalités | Oui si run inclus | Architecte, Chef de projet |
| H2 | Exigences de réversibilité, propriété intellectuelle | Valeur cédée, coût de sortie | Non | Avant-vente, Commercial |
| H3 | Principaux risques et qui les porte | Partage du risque = choix du modèle | Oui | Chef de projet, Direction |

## Règle de complétude
- **Complet** : toutes les données « Oui » sont `Confirmée`.
- **Exploitable avec hypothèses** : toutes les données « Oui » sont au moins `Hypothèse`.
  Lister chaque hypothèse dans les risques de l'offre.
- **Incomplet** : au moins une donnée « Oui » est `Manquante`.
