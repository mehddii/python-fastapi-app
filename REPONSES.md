# Réponses — TP 8

## Q1

La matrice de base génère **6 jobs** :

- `ubuntu-latest` avec Python `3.11`
- `ubuntu-latest` avec Python `3.12`
- `ubuntu-latest` avec Python `3.13`
- `windows-latest` avec Python `3.11`
- `windows-latest` avec Python `3.12`
- `windows-latest` avec Python `3.13`

## Q2

La matrice génère toujours **6 jobs**. Le produit cartésien initial contient 6 combinaisons, `exclude` retire `windows-latest` avec Python `3.11`, puis `include` ajoute `ubuntu-latest` avec Python `3.14` et `experimental: true` : `6 - 1 + 1 = 6`.

## Q3

Une règle `exclude` visant Python `3.14` ne supprimerait rien, car `exclude` est appliqué aux combinaisons produites par les axes de la matrice avant `include`. La version `3.14` ne figure pas dans l'axe `python-version` initial ; elle est ajoutée seulement ensuite par `include`.
