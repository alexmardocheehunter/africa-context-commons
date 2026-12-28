![Africa Context Commons : un tissage qui se transforme en grille de fiches de données](assets/banner.jpg)

# Africa Context Commons

**Des faits sourcés sur la vie quotidienne et l'économie de pays africains, pour les humains et pour les machines.**

[![check](https://github.com/alexmardocheehunter/africa-context-commons/actions/workflows/check.yml/badge.svg)](https://github.com/alexmardocheehunter/africa-context-commons/actions/workflows/check.yml)
[![CC BY 4.0](https://img.shields.io/badge/donn%C3%A9es%20%2F%20data-CC%20BY%204.0-2f6f4f)](LICENSE)
[![MIT](https://img.shields.io/badge/code-MIT-444)](LICENSE-CODE)

Français · [English](README.en.md)

Comment paie-t-on à Dakar, à Lagos ou à Goma ? Avec quels frais, dans quelle langue, avec quelles contraintes ? Les produits numériques et les systèmes d'IA répondent souvent par des idées générales, ou fausses. Africa Context Commons (ACC) rassemble des faits précis, situés et datés, chacun avec sa source et ses limites.

**83 fiches · 283 affirmations · 333 sources · 8 pays · 10 domaines**

> [!IMPORTANT]
> **Version 0.1, à relire.** Les fiches ont été rédigées avec l'aide d'IA. Une IA a retrouvé dans une source, ou corrigé d'après elle, 258 affirmations sur 283. **Aucune n'a encore été confirmée par une personne.** Vérifiez la source avant toute décision importante. Détail dans [PROJECT_STATUS.md](PROJECT_STATUS.md).

## À quoi ressemble une affirmation

```json
{
  "id": "SN-PAY-002.F1",
  "statement": "La loi n° 2025-17 du 27 septembre 2025 instaure une taxe de 0,5 % du montant, plafonnée à 2 000 FCFA.",
  "evidence_type": "documented_observation",
  "attribution": "Communiqué d'Orange Finances Mobiles Sénégal, AllAfrica",
  "period": "Depuis le 17 décembre 2025",
  "source_ids": ["SRC-SN-009", "SRC-SN-806"],
  "source_check": "figures_found"
}
```

Une statistique officielle, un témoignage et une hypothèse n'ont pas la même portée : `evidence_type` le dit toujours. Quand deux sources se contredisent, les deux sont gardées et l'écart est expliqué.

## Pays

| Pays | Fiches | État |
|---|---|---|
| [Nigeria](countries/nigeria/README.md) | 14 | Première version |
| [Côte d'Ivoire](countries/cote-d-ivoire/README.md) | 13 | Première version, deux études croisées |
| [Burkina Faso](countries/burkina-faso/README.md) | 11 | Première version |
| [Bénin](countries/benin/README.md) | 10 | Première version |
| [Sénégal](countries/senegal/README.md) | 10 | Première version |
| [Togo](countries/togo/README.md) | 10 | Première version |
| [RD Congo](countries/rd-congo/README.md) | 10 | Partiel : ni population, ni pauvreté, ni emploi |
| [Cameroun](countries/cameroun/README.md) | 5 | Insuffisant |

## Domaines

[Population](domains/POP.md) · [Conditions de vie](domains/SOC.md) · [Emploi](domains/WORK.md) · [Entreprises](domains/SME.md) · [Paiements](domains/PAY.md) · [Numérique](domains/DIG.md) · [Consommation](domains/CONS.md) · [Langues](domains/LANG.md) · [Vie quotidienne](domains/LIFE.md) · [Confiance](domains/TRUST.md)

## Utiliser les données

Aucune installation ni clé :

```python
import json
from urllib.request import urlopen

URL = "https://raw.githubusercontent.com/alexmardocheehunter/africa-context-commons/main/data/cards.json"
cards = json.load(urlopen(URL))

for card in cards:
    if card["country"] == "SN" and card["domain"] == "PAY":
        for fact in card["facts"]:
            print(fact["id"], fact["evidence_type"], fact["source_check"], fact["statement"])
```

| Fichier | Contenu |
|---|---|
| [`data/cards.json`](data/cards.json) | Toutes les fiches |
| [`data/index.json`](data/index.json) | Index léger : identifiant, pays, domaine, titre, confiance, chemin |
| `countries/<pays>/cards/<ID>.json` | Une fiche |
| [`sources/registry.json`](sources/registry.json) | Registre des sources, avec leurs URL |
| [`schemas/`](schemas) | Schémas JSON |

Affichez toujours `evidence_type`, `period`, `source_check` et les `limitations` de la fiche avec une affirmation.

## Retrouver une source

Cherchez les `source_ids` d'une affirmation dans `sources/registry.json`. Une liste vide signifie qu'aucune source identifiable n'a été trouvée. `check_note`, s'il est présent, dit ce que la vérification a constaté.

`evidence.quote` cite l'étude générée par IA d'où l'affirmation est partie. Ces études ne sont pas publiées, car elles nomment des personnes et citent des tiers. La référence qui compte est la source liée.

## Limites

- Une fiche nationale ne décrit pas chaque région, encore moins chaque personne. Huit pays ne représentent pas un continent.
- Les sources surreprésentent les capitales, les personnes connectées et le français ou l'anglais écrits.
- Les réseaux sociaux et les audiences publicitaires ne sont pas des échantillons représentatifs.
- Les expressions locales n'ont pas encore été relues par des locuteurs.

## Contribuer

La contribution la plus utile aujourd'hui : **ouvrir une source et confirmer, ou corriger, une affirmation.** Aucun code n'est nécessaire.

- [Signaler une erreur ou une information dépassée](https://github.com/alexmardocheehunter/africa-context-commons/issues/new/choose)
- [Guide de contribution](CONTRIBUTING.md) et [modèle de fiche](templates/card.json)

```sh
pip install -r tools/requirements.txt
python tools/acc.py build      # contrôle, puis régénère les pages
python tools/test_acc.py
```

## Documentation

[Méthodologie](docs/METHODOLOGY.md) · [Architecture](docs/ARCHITECTURE.md) · [Inventaire des études](docs/RESEARCH_INVENTORY.md) · [Personas synthétiques](personas/README.md) · [Droits](docs/CONTENT_RIGHTS.md)

## Licence

Données et textes sous [CC BY 4.0](LICENSE), code sous [MIT](LICENSE-CODE). Les propos de tiers cités restent à leurs auteurs. [Comment citer ACC](docs/CONTENT_RIGHTS.md#attribution).
