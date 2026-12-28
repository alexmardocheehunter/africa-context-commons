"""Contrôle et génération d'Africa Context Commons.

    python tools/acc.py check    contrôle schémas, extraits, chiffres, sources
    python tools/acc.py build    contrôle, puis régénère Markdown et index

Les JSON sont la référence. Les .md de countries/ et domains/ et le dossier
data/ sont générés : ne pas les modifier à la main.
"""
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRIVATE = "sources/research/"  # études de départ, absentes de la version publique
NOTICE = "<!-- Fichier généré par tools/acc.py. Modifier le JSON, pas ce fichier. -->\n\n"

EVIDENCE = {
    "official_statistic": "Statistique officielle",
    "study_result": "Résultat d'étude",
    "documented_observation": "Observation documentée",
    "individual_testimony": "Témoignage individuel",
    "recurring_trend": "Tendance récurrente",
    "hypothesis": "Hypothèse",
    "unknown": "Information inconnue",
}
CHECKS = {
    "not_checked": "non vérifié à la source",
    "figures_found": "chiffres retrouvés dans la source, contexte relu par une IA",
    "source_differs": "l'étude se trompait ; affirmation corrigée d'après la source",
    "confirmed": "confirmé à la source par une personne",
}
CONFIDENCE = {"high": "Élevé", "medium": "Moyen", "low": "Faible"}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def plain(line):
    """Retire gras et marqueurs de citation d'une ligne d'étude."""
    line = re.sub(r"\\?\[\d+\\?\]", "", line).replace("*", "")
    return re.sub(r"\s+", " ", line).strip()


def numbers(text):
    """Nombres d'un texte, espaces de milliers et ponctuation finale retirés."""
    joined = re.sub(r"(?<=\d)[\s\u00a0\u202f](?=\d{3}(?!\d))", "", text)
    return {n.replace(".", ",") for n in re.findall(r"\d+(?:[.,]\d+)?", joined)}


def load_all():
    data = {
        "countries": load(ROOT / "countries" / "countries.json"),
        "domains": load(ROOT / "domains" / "domains.json"),
        "sources": load(ROOT / "sources" / "registry.json"),
        "studies": load(ROOT / "sources" / "studies.json"),
        "cards": [],
        "personas": [],
    }
    for path in sorted((ROOT / "countries").glob("*/cards/*.json")):
        data["cards"].append((path, load(path)))
    for path in sorted((ROOT / "personas").glob("*/*.json")):
        data["personas"].append((path, load(path)))
    return data


def check(data):
    from jsonschema import Draft202012Validator, FormatChecker

    errors = []

    def validate(kind, item, label):
        schema = load(ROOT / "schemas" / f"{kind}.schema.json")
        for err in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(item):
            errors.append(f"{label}: {err.json_path} {err.message[:200]}")

    def unique(ids, label):
        errors.extend(f"{label}: identifiant en double {i}" for i, n in Counter(ids).items() if n > 1)

    for item in data["sources"]:
        validate("source", item, item.get("id"))
    unique([s["id"] for s in data["sources"]], "registre")

    lines = {}
    for study in data["studies"]:
        validate("study", study, study.get("id"))
        path = ROOT / study["file"]
        if not path.is_file():
            if study["file"].startswith(PRIVATE):
                continue
            errors.append(f"{study['id']}: fichier absent {study['file']}")
            continue
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != study["sha256"]:
            errors.append(f"{study['id']}: le document archivé a été modifié")
        lines[study["id"]] = [plain(x) for x in raw.decode("utf-8-sig").splitlines()]
    unique([s["id"] for s in data["studies"]], "études")

    slugs = {c["code"]: c["slug"] for c in data["countries"]}
    domains = {d["code"] for d in data["domains"]}
    sources = {s["id"] for s in data["sources"]}
    studies = {s["id"] for s in data["studies"]}
    used, facts_seen = set(), set()
    unique([c.get("id") for _, c in data["cards"]], "fiches")

    for path, card in data["cards"]:
        before = len(errors)
        validate("card", card, path.name)
        if len(errors) > before:
            continue
        cid = card["id"]
        country, domain, _ = cid.split("-")
        if (country, domain) != (card["country"], card["domain"]) or domain not in domains:
            errors.append(f"{cid}: pays ou domaine incohérent avec l'identifiant")
        if path.stem != cid or path.parent.parent.name != slugs.get(country):
            errors.append(f"{cid}: fichier mal nommé ou mal rangé")
        own = [f["id"] for f in card["facts"]]
        unique(own, cid)
        facts_seen.update(own)
        for fact in card["facts"]:
            fid, ev = fact["id"], fact["evidence"]
            if not fid.startswith(cid + "."):
                errors.append(f"{fid}: n'appartient pas à {cid}")
            quote = plain(ev["quote"])
            if ev["study_id"] not in studies:
                errors.append(f"{fid}: étude inconnue {ev['study_id']}")
            elif ev["study_id"] in lines and not any(quote in line for line in lines[ev["study_id"]]):
                errors.append(f"{fid}: extrait introuvable dans {ev['study_id']}")
            extra = numbers(fact["statement"]) - numbers(quote) - numbers(fact["period"] or "")
            if fact["source_check"] != "not_checked":
                extra -= numbers(fact.get("check_note", ""))
            if extra:
                errors.append(f"{fid}: nombres absents de l'extrait {sorted(extra)}")
            for sid in fact["source_ids"]:
                used.add(sid)
                if sid not in sources:
                    errors.append(f"{fid}: source inconnue {sid}")
            if fact["source_check"] == "source_differs" and not fact.get("check_note"):
                errors.append(f"{fid}: écart avec la source sans explication")
            if fact["source_check"] != "not_checked" and not fact["source_ids"]:
                errors.append(f"{fid}: vérifié à la source, mais aucune source")
        if card["confidence"] == "high" and any(f["source_check"] != "confirmed" for f in card["facts"]):
            errors.append(f"{cid}: 'high' exige que chaque affirmation soit confirmée à la source")
        for div in card["divergences"]:
            for fid in div["facts"]:
                if fid not in own:
                    errors.append(f"{cid}: divergence vers une affirmation absente {fid}")

    errors.extend(f"registre: source jamais citée {s}" for s in sorted(sources - used))

    card_ids = {c.get("id") for _, c in data["cards"]}
    for path, persona in data["personas"]:
        before = len(errors)
        validate("persona", persona, path.name)
        if len(errors) > before:
            continue
        for cid in persona["card_ids"]:
            if cid not in card_ids:
                errors.append(f"{path.name}: fiche inconnue {cid}")
        for traits in persona.values():
            for trait in traits if isinstance(traits, list) else []:
                for fid in trait.get("fact_ids", []) if isinstance(trait, dict) else []:
                    if fid not in facts_seen:
                        errors.append(f"{path.name}: affirmation inconnue {fid}")
    return errors


def card_md(card, sources, names, domains):
    out = [NOTICE + f"# {card['id']} : {card['title']}\n", card["description"] + "\n"]
    out.append("| | |\n|---|---|")
    out.append(f"| Pays | {names[card['country']]} |")
    out.append(f"| Domaine | {domains[card['domain']]} |")
    out.append(f"| Périmètre géographique | {card['geographic_scope']} |")
    out.append(f"| Population concernée | {card['population_scope']} |")
    out.append(f"| Niveau de confiance | {CONFIDENCE[card['confidence']]} |")
    out.append(f"| Dernière relecture | {card['last_reviewed']} (contre l'étude archivée) |\n")
    out.append("## Informations documentées\n")
    for f in card["facts"]:
        num = f["id"].split(".")[1]
        refs = ", ".join(f"[{s}]({sources[s]['url']})" for s in f["source_ids"]) or "aucun lien fourni par l'étude"
        out.append(f"**{num}. {f['statement']}**\n")
        out.append(f"- Nature : {EVIDENCE[f['evidence_type']]}")
        out.append(f"- Origine : {f['attribution']}")
        out.append(f"- Période : {f['period'] or 'non précisée'}")
        out.append(f"- Sources : {refs}")
        out.append(f"- Vérification : {CHECKS[f['source_check']]}" + (f". {f['check_note']}" if f.get("check_note") else ""))
        quote = f["evidence"]["quote"].strip("| ").replace("|", "/")
        out.append(f"- Extrait de {f['evidence']['study_id']} : « {quote} »\n")
    if card["divergences"]:
        out.append("## Divergences\n")
        for d in card["divergences"]:
            refs = ", ".join(x.split(".")[1] for x in d["facts"])
            out.append(f"- **{d['topic']}** ({refs}) : {d['explanation']}")
        out.append("")
    out.append("## Limites et réserves\n")
    out.extend(f"- {x}" for x in card["limitations"])
    return "\n".join(out) + "\n"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def build(data):
    sources = {s["id"]: s for s in data["sources"]}
    names = {c["code"]: c["name"] for c in data["countries"]}
    domains = {d["code"]: d["name"] for d in data["domains"]}
    cards = [c for _, c in data["cards"]]

    for old in list((ROOT / "countries").glob("*/cards/*.md")) + list((ROOT / "domains").glob("*.md")):
        old.unlink()
    for path, card in data["cards"]:
        write(path.with_suffix(".md"), card_md(card, sources, names, domains))

    for country in data["countries"]:
        mine = [c for c in cards if c["country"] == country["code"]]
        studies = [s for s in data["studies"] if s["country"] == country["code"]]
        out = [NOTICE + f"# {country['name']} ({country['code']})\n"]
        if mine:
            out.append("| Fiche | Titre | Domaine | Confiance |\n|---|---|---|---|")
            out.extend(f"| [{c['id']}](cards/{c['id']}.md) | {c['title']} | {domains[c['domain']]} | {CONFIDENCE[c['confidence']]} |" for c in mine)
            missing = [n for k, n in domains.items() if k not in {c["domain"] for c in mine}]
            out.append(f"\nDomaines sans fiche : {', '.join(missing) or 'aucun'}.\n")
        else:
            out.append("**Pays non documenté à ce jour.** Une étude est archivée, mais aucune fiche n'en a été tirée.\n")
        out.append("## Études de départ\n")
        out.extend(f"- {s['id']} (non publiée)" if s["file"].startswith(PRIVATE) else f"- [{s['id']}](../../{s['file']})" for s in studies)
        write(ROOT / "countries" / country["slug"] / "README.md", "\n".join(out) + "\n")

    slugs = {c["code"]: c["slug"] for c in data["countries"]}
    for dom in data["domains"]:
        mine = [c for c in cards if c["domain"] == dom["code"]]
        out = [NOTICE + f"# {dom['name']} ({dom['code']})\n", dom["description"] + "\n",
               "Les fiches sont rassemblées par thème. Les définitions et les années diffèrent d'un pays à l'autre : ne pas comparer deux chiffres sans lire leurs réserves.\n"]
        out.append("| Fiche | Pays | Titre | Confiance |\n|---|---|---|---|")
        out.extend(f"| [{c['id']}](../countries/{slugs[c['country']]}/cards/{c['id']}.md) | {names[c['country']]} | {c['title']} | {CONFIDENCE[c['confidence']]} |" for c in mine)
        write(ROOT / "domains" / f"{dom['code']}.md", "\n".join(out) + "\n")

    write(ROOT / "data" / "cards.json", json.dumps(cards, ensure_ascii=False, indent=1) + "\n")
    index = [{"id": c["id"], "country": c["country"], "domain": c["domain"], "title": c["title"],
              "confidence": c["confidence"], "last_reviewed": c["last_reviewed"],
              "path": f"countries/{slugs[c['country']]}/cards/{c['id']}.json"} for c in cards]
    write(ROOT / "data" / "index.json", json.dumps(index, ensure_ascii=False, indent=1) + "\n")


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("check", "build"):
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    data = load_all()
    errors = check(data)
    if errors:
        print("\n".join(errors))
        sys.exit(f"{len(errors)} erreur(s)")
    if sys.argv[1] == "build":
        build(data)
    facts = [f for _, c in data["cards"] for f in c["facts"]]
    absent = sum(not (ROOT / s["file"]).is_file() for s in data["studies"])
    if absent:
        print(f"{absent} étude(s) non publiée(s) : leurs extraits n'ont pas été recontrôlés")
    print(f"OK : {len(data['cards'])} fiches, {len(facts)} affirmations, {len(data['sources'])} sources, {len(data['studies'])} études")


if __name__ == "__main__":
    main()
