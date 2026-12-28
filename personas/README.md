# Personas synthétiques

**Aucun persona n'est publié à ce jour.** Ce dossier fixe les règles et la structure.

Un persona est un profil **fictif** qui aide à concevoir et tester une application. Il ne décrit aucune personne réelle et ne représente pas statistiquement une population.

## Règles

1. Chaque trait porte `basis` :
   - `documented` : appuyé par au moins une affirmation (`fact_ids`) ;
   - `design_choice` : détail inventé pour l'exercice, sans valeur documentaire.
2. Un taux national n'est pas un trait individuel. « 37 % des adultes ont un compte » ne dit pas si ce persona en a un : c'est un `design_choice`.
3. La religion, l'origine ethnique et la langue maternelle n'ont pas de champ. Ne les glissez pas dans un texte libre.
4. `label` décrit un rôle, sans nom de personne.
5. L'avertissement (`disclaimer`) est obligatoire et son texte est fixe.

Modèle : [`templates/persona.json`](../templates/persona.json). Emplacement : `personas/<pays>/PER-XX-NNN.json`. Le contrôle vérifie le schéma et l'existence des affirmations citées ; la règle 3 se vérifie à la relecture.
