# Contribuer

Règle centrale : **ne rien affirmer sans source, et ne jamais présenter une hypothèse comme un fait.** Une petite fiche solide vaut mieux qu'une grande fiche douteuse.

## Signaler une erreur ou une information dépassée

Indiquez l'identifiant (`SN-PAY-001.F4`), le problème constaté et une source avec sa date. Une valeur plus récente ne remplace pas automatiquement l'ancienne : si la méthode diffère, les deux sont conservées et la divergence est expliquée.

## Ajouter une fiche

1. Copiez [`templates/card.json`](templates/card.json) vers `countries/<pays>/cards/<ID>.json`. Prenez le numéro suivant du couple pays-domaine. Un identifiant supprimé n'est jamais réutilisé.
2. Ajoutez vos sources dans `sources/registry.json`. Mettez `null` pour une métadonnée inconnue, ne la devinez pas.
3. Citez dans `evidence.quote` l'extrait exact, sur une seule ligne, d'une note de lecture rédigée par vous et rangée dans `sources/notes/`, déclarée dans `sources/studies.json`. N'ajoutez jamais le document protégé lui-même.
4. Lancez `python tools/acc.py build`. Il refuse un extrait introuvable, un nombre absent de l'extrait ou une source inconnue.
5. Relisez la fiche Markdown générée. Ne modifiez jamais un fichier `.md` de `countries/` ou `domains/` à la main.

## Confirmer une affirmation à la source

C'est la contribution la plus utile aujourd'hui. Ouvrez la source primaire, vérifiez le chiffre, l'année, la population et la définition, puis passez `source_check` à `confirmed`. Si la source dit autre chose, corrigez l'affirmation, passez `source_check` à `source_differs` et expliquez l'écart dans `check_note`.

## À vérifier avant de proposer

- [ ] La nature de la preuve (`evidence_type`) est exacte.
- [ ] La période et la population sont précisées ou explicitement inconnues.
- [ ] Les limites sont propres à la fiche, pas génériques.
- [ ] Aucune généralisation d'une ville à un pays, ni d'un pays au continent.
- [ ] Aucun nom de particulier, numéro de téléphone ou détail privé.
- [ ] Expressions locales : attestées par une source et, si possible, relues par un locuteur.
- [ ] Citations courtes ; aucun document protégé reproduit.

## Licence de vos contributions

En proposant un changement, vous acceptez sa publication sous CC BY 4.0 pour les données et les textes, sous MIT pour le code.

## Refusé

Statistiques sans origine, proverbes ou expressions inventés, stéréotypes, contenus copiés sans droit, parts de marché revendiquées présentées comme établies.
