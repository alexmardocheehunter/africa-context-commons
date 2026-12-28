![Africa Context Commons: a woven textile turning into a grid of data cards](assets/banner.jpg)

# Africa Context Commons

**Sourced facts about everyday life and the economy in African countries, for people and for machines.**

[![check](https://github.com/alexmardocheehunter/africa-context-commons/actions/workflows/check.yml/badge.svg)](https://github.com/alexmardocheehunter/africa-context-commons/actions/workflows/check.yml)
[![CC BY 4.0](https://img.shields.io/badge/donn%C3%A9es%20%2F%20data-CC%20BY%204.0-2f6f4f)](LICENSE)
[![MIT](https://img.shields.io/badge/code-MIT-444)](LICENSE-CODE)

[Français](README.md) · English

How do people pay in Dakar, Lagos or Goma? At what cost, in which language, under which constraints? Digital products and AI systems often answer with generalities, or get it wrong. Africa Context Commons (ACC) collects specific, located and dated facts, each with its source and its limits.

**83 cards · 283 facts · 316 sources · 8 countries · 10 domains**

> [!IMPORTANT]
> **Version 0.1, needs review.** The cards were written with the help of AI. An AI found 245 of the 283 facts in a source, or corrected them from it. **None has been confirmed by a person yet.** Check the source before any important decision. Details in [PROJECT_STATUS.md](PROJECT_STATUS.md) (French).

The cards and documentation are in French. Field names and codes are in English.

## What a fact looks like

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

An official statistic, a testimony and a hypothesis do not carry the same weight: `evidence_type` always says which one it is. When two sources disagree, both are kept and the gap is explained.

## Countries

| Country | Cards | Status |
|---|---|---|
| [Nigeria](countries/nigeria/README.md) | 14 | First version |
| [Côte d'Ivoire](countries/cote-d-ivoire/README.md) | 13 | First version, two studies compared |
| [Burkina Faso](countries/burkina-faso/README.md) | 11 | First version |
| [Benin](countries/benin/README.md) | 10 | First version |
| [Senegal](countries/senegal/README.md) | 10 | First version |
| [Togo](countries/togo/README.md) | 10 | First version |
| [DR Congo](countries/rd-congo/README.md) | 10 | Partial: no population, poverty or employment data |
| [Cameroon](countries/cameroun/README.md) | 5 | Insufficient |

## Domains

[Population](domains/POP.md) · [Living conditions](domains/SOC.md) · [Employment](domains/WORK.md) · [Businesses](domains/SME.md) · [Payments](domains/PAY.md) · [Digital](domains/DIG.md) · [Consumption](domains/CONS.md) · [Languages](domains/LANG.md) · [Daily life](domains/LIFE.md) · [Trust](domains/TRUST.md)

## Use the data

No install, no key:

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

| File | Content |
|---|---|
| [`data/cards.json`](data/cards.json) | All cards |
| [`data/index.json`](data/index.json) | Light index: id, country, domain, title, confidence, path |
| `countries/<country>/cards/<ID>.json` | One card |
| [`sources/registry.json`](sources/registry.json) | Source registry, with URLs |
| [`schemas/`](schemas) | JSON schemas |

Always show `evidence_type`, `period`, `source_check` and the card's `limitations` next to a fact.

## Trace a source

Look up a fact's `source_ids` in `sources/registry.json`. An empty list means no identifiable source was found. `check_note`, when present, says what the check found.

`evidence.quote` cites the AI-generated study the fact came from. Those studies are not published, because they name people and quote third parties. The linked source is the reference that matters.

## Limits

- A national card does not describe every region, let alone every person. Eight countries do not stand for a continent.
- Sources over-represent capitals, connected people and written French or English.
- Social networks and advertising audiences are not representative samples.
- Local expressions have not been reviewed by speakers yet.

## Contribute

The most useful contribution today: **open a source and confirm, or correct, a fact.** No code needed, and issues in English are welcome.

- [Report an error or outdated information](https://github.com/alexmardocheehunter/africa-context-commons/issues/new/choose)
- [Contribution guide](CONTRIBUTING.md) (French) and [card template](templates/card.json)

## License

Data and text under [CC BY 4.0](LICENSE), code under [MIT](LICENSE-CODE). Quoted third-party statements remain with their authors. [How to cite ACC](docs/CONTENT_RIGHTS.md#attribution).
