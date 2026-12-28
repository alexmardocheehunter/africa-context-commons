# État du projet

Version 0.1, 28 décembre 2026. Première version publique.

## Réalisé

- 83 fiches et 283 affirmations sur huit pays, en JSON et en Markdown.
- 333 sources au registre, 9 études de départ, archivées à l'identique et non publiées.
- 30 divergences conservées et expliquées.
- Quatre schémas JSON, deux modèles, un outil de contrôle et de génération, un test.

Répartition des affirmations : 106 statistiques officielles, 90 résultats d'études, 70 observations documentées, 7 tendances récurrentes, 5 informations inconnues, 4 témoignages, 1 hypothèse.

## Vérification des statistiques officielles

Faite par une IA le 28 décembre 2026 : recherche des chiffres dans les sources, puis relecture du contexte (année, population, définition). Les résultats d'études ont été vérifiés de la même façon (section suivante).

| Résultat | Nombre |
|---|---|
| Retrouvées dans une source | 96 |
| Corrigées, l'étude se trompait | 8 |
| Non retrouvées, ou en partie seulement | 2 |

Pour 32 des 104 statistiques retrouvées ou corrigées, la source lue est un relais (presse, site commercial, agrégateur) et non l'organisme producteur.

**Corrigées**

| Affirmation | L'étude disait | La source dit |
|---|---|---|
| CI-WORK-001.F1 | Emploi informel : 81,5 % au T1 2026 | 86,5 % ; 81,5 % est la moyenne de 2025 |
| NG-WORK-001.F3 | Chômage : 4,3 % au T1 2024 | 5,3 % ; 4,3 % est le taux du T2 2024 |
| NG-PAY-002.F1 | 11,2 milliards de transactions pour le NIP | Total des transactions traitées par NIBSS |
| CM-PAY-001.F1 | Mobile money : 57,5 % des 15 ans et plus | 42,7 % au niveau national |
| CM-SOC-001.F3 | Électricité : 60,2 % des ménages | 60,2 % de la population |
| BF-SME-001.F1 | 2 624 349 unités non agricoles en 2023 | Ce total inclut 204 017 unités du secteur primaire |
| CM-POP-001.F3 | 50,9 % d'urbains en 2018 | 55,4 % des femmes et 56,4 % des hommes de 15 à 49 ans |
| CI-WORK-001.F2 | Emploi informel : 82,4 %, sans date ni lien | 82,4 % en 2025 selon le gouvernement ; valeur du T4 2025 chez l'ANStat |

**Non retrouvées ou incomplètes** : BF-TRUST-001.F1, TG-WORK-001.F1. Chaque fiche dit ce qui a été constaté.

## Vérification des résultats d'études

Même méthode, le même jour, pour les 90 résultats d'études.

| Résultat | Nombre |
|---|---|
| Retrouvés dans une source | 77 |
| Corrigés, l'étude se trompait ou manquait de précision | 7 |
| Non retrouvés, ou en partie seulement | 6 |

Pour 16 des 84 résultats retrouvés ou corrigés, la seule source est un article de presse.

**Corrigés**

| Affirmation | L'étude disait | La source dit |
|---|---|---|
| NG-SOC-001.F2 | Manque de revenu en 2024 : 96 % | 95 % ; 96 % date de 2022 |
| NG-SOC-001.F3 | Manque de nourriture en 2024 : 84 % | 82 % ; 84 % date de 2022 |
| CI-WORK-001.F4 | 85,04 % des jeunes en emploi sont passés par leur réseau | 85,04 % de ceux qui sont passés par leur réseau sont en emploi (tableau 1) |
| CI-SOC-001.F3 | 88 % mécontents des prix, sans population précisée | 88 % des jeunes Ivoiriens |
| BF-LIFE-001.F3 | 69 % des déplacements urbains en deux-roues | Ouagadougou seulement |
| CD-DIG-002.F1 | ChatGPT « loin devant » | 71,8 %, contre 59,1 % pour les traducteurs |
| SN-DIG-001.F4 | Aucune donnée sur l'IA générative | Estimations de Microsoft : 12,9 % puis 13,9 % des 15-64 ans |

**Non retrouvés ou incomplets** : CI-PAY-003.F1, SN-LANG-001.F3, BF-CONS-001.F1, BF-PAY-002.F2, BF-PAY-002.F3, NG-LANG-001.F3. Chaque fiche dit ce qui a été constaté.

## Vérification des observations documentées

Même méthode, le même jour, pour les 70 observations. Un témoignage a aussi été corrigé (CI-CONS-001.F1). Les 16 dernières affirmations (7 tendances, 5 informations inconnues, 3 témoignages, 1 hypothèse) n'ont pas été vérifiées.

| Résultat | Nombre |
|---|---|
| Retrouvées dans une source | 64 |
| Corrigées, l'étude ou la fiche se trompait | 5 |
| Non retrouvées, ou en partie seulement | 1 |

Pour 58 des 69 observations retrouvées ou corrigées, il n'y a que de la presse, des sites commerciaux, des lexiques ou des sites non classés.

**Corrigées**

| Affirmation | Avant | La source dit |
|---|---|---|
| TG-SME-001.F2 | Deux prix pour une entreprise individuelle : 25 400 ou 28 250 FCFA | 25 400 pour une entreprise individuelle, 28 250 pour une société |
| CD-LIFE-001.F4 | Pénurie d'eau à Mbuji-Mayi en mai 2026 | Novembre 2025 |
| CI-SME-002.F2 | Arrêté n° 0377 | N° 0337 ; 0377 vient d'un article de presse |
| CI-PAY-003.F2 | « Abidjan et Yopougon », calcul sur 30 jours généralisé | Koumassi et Yopougon, à Abidjan ; calcul d'une seule organisatrice |
| CI-PAY-002.F5 | 70 % pour Wave selon un analyste, octobre 2026 | Déclaration du directeur général de Wave, date incertaine |
| CI-CONS-001.F1 | Propos rattaché à la Côte d'Ivoire | Entrepreneur actif dans plus de dix pays, aucun précisé |

**Non retrouvée** : TG-LANG-001.F2.

## Couverture

Nombre de fiches par domaine :

| Pays | POP | SOC | WORK | SME | PAY | DIG | CONS | LANG | LIFE | TRUST | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Côte d'Ivoire | 1 | 1 | 1 | 2 | 3 | 1 | 1 | 1 | 1 | 1 | 13 |
| Nigeria | 1 | 1 | 1 | 2 | 3 | 2 | 1 | 1 | 1 | 1 | 14 |
| Burkina Faso | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 11 |
| Sénégal | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | – | 1 | 10 |
| Bénin | 1 | 1 | 1 | 1 | 2 | 1 | – | 1 | 1 | 1 | 10 |
| Togo | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | – | 10 |
| RD Congo | – | – | – | 1 | 3 | 2 | 1 | 1 | 1 | 1 | 10 |
| Cameroun | 1 | 1 | 1 | – | 1 | 1 | – | – | – | – | 5 |

Le **Cameroun** n'est pas considéré comme documenté. La **RD Congo** l'est en partie : son étude ne donne aucune statistique nationale de population, de pauvreté ou d'emploi.

## Incomplet

- **Consommation et confiance** : surtout des sources qualitatives, locales ou commerciales.
- **Langues** : expressions non relues par des locuteurs ; peu de matière hors des capitales.
- **Vie quotidienne** : presque rien sur le monde rural.
- **Inconnu dans les études** : audience de WhatsApp et de TikTok, part des espèces dans les paiements, usage de l'IA.
- **Registre** : méthode renseignée pour 30 sources sur 333 ; 22 titres absents des études.

## Problèmes rencontrés

1. **Aucune affirmation n'est confirmée par une personne.** Vingt et une affirmations vérifiées sur 267 étaient fausses, mal définies ou imprécises. Une relecture par IA peut elle-même laisser passer des erreurs. Aucune fiche n'a donc une confiance élevée : 53 moyennes, 30 faibles.
2. **8 affirmations n'ont pas de lien** : 5 informations inconnues, 2 tendances et 1 hypothèse.
3. **30 des 260 premiers liens n'ont pas répondu normalement** le 28 décembre 2026 : 5 pages introuvables (SRC-BJ-018, SRC-CD-051, SRC-CI-026, SRC-NG-104, SRC-TG-011), les autres bloquées ou en erreur, peut-être temporairement. Un lien qui répond ne prouve pas que la page contient le chiffre.
4. **Beaucoup de statistiques officielles passent par la presse** : 126 sources sur 333 sont des articles.
5. **Les études nomment des personnes et citent des tiers.** Elles ne sont donc pas publiées : un tiers ne peut pas recontrôler les extraits `evidence.quote`, seulement les sources liées.

## Décisions de publication

- [x] Études de départ exclues du dépôt ([droits sur les contenus](docs/CONTENT_RIGHTS.md)).
- [x] Licences : CC BY 4.0 pour les données, MIT pour le code.
- [ ] Faire confirmer par une personne au moins les statistiques officielles : pas encore fait, signalé dans le README.

## Prochaines priorités

1. Faire relire les fiches par une personne, en commençant par les 21 corrections et les 9 affirmations non retrouvées.
2. Réexporter l'étude du Cameroun avec ses sources.
3. Faire relire les fiches de langue par des locuteurs.
4. Compléter la RD Congo : population, pauvreté, emploi.
5. Construire les premiers personas, une fois les fiches confirmées.
