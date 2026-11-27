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

## Q4

Avec `fail-fast: true`, l'exécution observée sur le commit `895122c` a produit **3 jobs réussis, 1 job échoué et 2 jobs annulés**. L'échec de Windows avec Python `3.12` a provoqué l'annulation d'Ubuntu avec Python `3.11` et de Windows avec Python `3.13`.

Avec `fail-fast: false`, l'exécution du commit `609a102` a laissé les six jobs aller jusqu'à leur propre conclusion : **4 jobs réussis, 2 jobs échoués et aucun job annulé**. Les deux versions Windows testées, Python `3.12` et `3.13`, ont échoué comme prévu.

Je choisirais `true` pour obtenir un retour rapide et économiser des ressources lorsqu'un premier échec rend la suite de la matrice inutile. Je choisirais `false` pour obtenir un diagnostic complet de toutes les plateformes et versions en une seule exécution.

## Q5

Deux raisons d'utiliser `max-parallel` en entreprise sont :

1. limiter le nombre de runners simultanés afin de maîtriser les quotas, la capacité disponible et les coûts ;
2. éviter de surcharger des ressources partagées, comme une base de données de test ou une API soumise à des limites de débit.

Lors de l'exécution finale du commit `221e81b`, l'interface a montré exactement deux jobs en cours pendant que les suivants restaient en attente. Les six jobs se sont ensuite terminés avec succès en 1 min 39 s.
