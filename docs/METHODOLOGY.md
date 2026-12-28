# Méthodologie

## Chaîne de preuve

```
source primaire  →  étude archivée  →  affirmation  →  fiche
(registry.json)     (research/)        (extrait exact)
```

Une affirmation reprend ce que dit l'étude. Elle ne prouve pas que l'étude a bien lu la source primaire : c'est le rôle de `source_check`.

| `source_check` | Sens |
|---|---|
| `not_checked` | Non vérifié, ou cherché et non retrouvé (voir `check_note`) |
| `figures_found` | Chiffres retrouvés dans une source, contexte relu par une IA, sans lecture humaine |
| `source_differs` | La source dit autre chose que l'étude : l'affirmation suit la source, `check_note` explique l'écart |
| `confirmed` | Une personne a vérifié valeur, année, population et définition |

La source consultée peut être un relais de presse : le type est indiqué dans le registre. En cas de `source_differs`, l'extrait de l'étude reste cité tel quel, même s'il contredit l'affirmation corrigée.

## Nature des preuves

| `evidence_type` | À utiliser pour |
|---|---|
| `official_statistic` | Recensement, enquête publique, régulateur, banque centrale, organisme public |
| `study_result` | Sondage, étude universitaire, institution internationale, agrégateur |
| `documented_observation` | Règle, tarif, événement, déclaration ou usage rapporté par une source |
| `individual_testimony` | Propos d'une personne ; ne vaut que pour elle |
| `recurring_trend` | Constat répété dans plusieurs sources, sans mesure |
| `hypothesis` | Supposition, formulée comme telle |
| `unknown` | Information cherchée et non trouvée |

La nature décrit l'origine de la donnée, même si elle a été relayée par la presse. `attribution` précise alors le relais.

## Niveau de confiance

- **`high`** : chaque affirmation est `confirmed`. Aucune fiche n'y est encore.
- **`medium`** : origine nommée et plausible, non confirmée par nous.
- **`low`** : sources commerciales, locales, anciennes, contradictoires ou sans lien.

## Divergences

Quand deux valeurs s'opposent, les deux restent dans la fiche. La section `divergences` explique l'écart probable. On ne calcule pas de moyenne et on ne tranche pas sans preuve.

## Source rattachée

Une source est rattachée si son numéro figure sur la ligne citée, en tête du tableau, ou si l'étude la nomme sans équivoque. Sinon `source_ids` reste vide.

## Identifiants

| Objet | Format | Exemple |
|---|---|---|
| Fiche | `PAYS-DOMAINE-NNN` | `CI-PAY-001` |
| Affirmation | `<fiche>.Fn` | `CI-PAY-001.F2` |
| Étude | `STU-PAYS-NN` | `STU-CI-02` |
| Source | `SRC-PAYS-NNN` | `SRC-SN-048` |
| Persona | `PER-PAYS-NNN` | `PER-BJ-001` |

Le pays suit le code ISO 3166-1 alpha-2. Le numéro d'une source est celui de la bibliographie de l'étude ; de 801 à 899, la source a été ajoutée lors d'une vérification ; à partir de 901, l'étude ne numérotait pas ses sources. Un identifiant est définitif : une fiche corrigée le garde, une fiche retirée ne le libère pas.

## Ce que les contrôles automatiques garantissent

`tools/acc.py check` vérifie que l'extrait existe dans l'étude si elle est présente (les études de départ ne sont pas publiées), que les nombres de l'affirmation figurent dans l'extrait, la période ou, après vérification, dans `check_note`, que les sources existent et que les études n'ont pas été modifiées.

Il ne vérifie **pas** l'exactitude de la source, le sens de la phrase, l'attribution ni la validité des liens. Une relecture humaine reste nécessaire.
