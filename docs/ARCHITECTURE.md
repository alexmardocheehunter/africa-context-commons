# Architecture

```
countries/<pays>/cards/   fiches : JSON (référence) et Markdown (généré)
domains/                  liste des domaines et pages par thème (générées)
data/                     cards.json et index.json (générés)
sources/research/         études de départ, conservées hors du dépôt public
sources/notes/            notes de lecture des contributeurs (à créer au besoin)
sources/studies.json      provenance, empreinte et limites des études
sources/registry.json     sources citées par les fiches
schemas/                  schémas JSON (draft 2020-12)
personas/                 règles des personas ; aucun persona à ce jour
templates/                modèles de fiche et de persona
tools/                    contrôle, génération et test
docs/                     méthode, architecture, inventaire, droits
```

## Décisions

**Le JSON est la référence, le Markdown est généré.** Deux versions écrites à la main finiraient par se contredire.

**L'unité de preuve est l'affirmation, pas la fiche.** Une fiche mêle souvent une statistique officielle et un témoignage. Nature, période, source et vérification sont donc portées par chaque affirmation.

**Une fiche appartient à un pays.** `domains/` ne contient que des vues : une fiche « transversale » inviterait à généraliser. Un domaine nouveau s'ajoute dans `domains/domains.json`.

**Les études sont archivées sans modification, mais ne sont pas publiées.** Elles nomment des personnes et citent des tiers. Leur empreinte SHA-256 est publiée et contrôlée quand elles sont présentes. Une correction se fait dans la fiche.

**Le registre ne contient que les sources citées.** Les bibliographies complètes restent dans les études.

**Des fichiers plutôt qu'une base de données.** À cette taille, Git donne l'historique et la relecture. `jsonschema` est la seule dépendance.

## Schémas

| Schéma | Objet |
|---|---|
| `card.schema.json` | Fiche, affirmations et divergences |
| `source.schema.json` | Source ; toute métadonnée inconnue vaut `null` |
| `study.schema.json` | Étude archivée |
| `persona.schema.json` | Persona synthétique |

`schema_version` figure dans chaque fiche. Un ajout facultatif garde la version majeure ; tout changement qui casse un lecteur existant l'augmente.

## Évolutions possibles

| Besoin | Point d'appui existant |
|---|---|
| Accès direct aux JSON | `data/cards.json`, dès la publication |
| Filtre par pays et domaine | Champs `country` et `domain` de `data/index.json` |
| Recherche | Index construit à partir de `title`, `description` et `statement` |
| API publique | Serveur en lecture seule sur `data/` ; les identifiants servent d'URL |
| Package Python ou JavaScript | Chargement de `data/` et types tirés des schémas |
| Interface conversationnelle | Récupération par affirmation ; chaque réponse cite `id` et `source_ids` |
| Générateur de personas | `persona.schema.json` impose le lien entre trait documenté et affirmation |

Aucun de ces outils n'est construit. Le premier utile serait la vérification assistée des sources, car elle conditionne la valeur des autres.
