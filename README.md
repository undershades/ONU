# Démographie mondiale (ONU)

Projet de BUT Informatique (SAÉ 1.01). Application web Flask, en architecture MVC, pour explorer
les données de population mondiale des Nations Unies (1950-2023 et projections).

## Fonctionnalités

- **Requêtes thématiques**, chacune en tableau ou en graphique :
  migrations, naissances et décès, continents, rapport hommes/femmes, régions, top 10 des pays,
  parts de la population mondiale, espérance de vie, projections.
- **Carte de densité** de l'Europe à partir de frontières GeoJSON.
- **Tableau de bord** des indicateurs clés entre 1950 et 2023.
- **Export** de chaque requête en CSV ou en Excel.

## Routes

| Route | Rôle |
|---|---|
| `/` | vue principale, choisie par les paramètres `query` et `view` |
| `/home` | page d'accueil |
| `/dashboard` | indicateurs clés 1950-2023 |
| `/download_csv` | export CSV de la requête courante |
| `/download_excel` | export Excel de la requête courante |

## Organisation

```
code-SAE101-beta/
├── app.py          # point d'entrée, enregistre les Blueprints
├── config.py       # chemins : base SQLite WorldPopulation.db, fichiers GeoJSON
└── controllers/
    ├── main_controller.py       # requêtes, vues et exports
    └── dashboard_controller.py  # tableau de bord
```

Ce dépôt ne contient que la partie contrôleur de l'application. Les dossiers `models/`, `templates/`,
`static/` et la base `database/WorldPopulation.db` ne sont pas inclus : sans eux, l'application ne
démarre pas.

## Lancer

Avec les dossiers manquants en place :

```bash
pip install flask pandas openpyxl
python app.py
```

Puis ouvrez http://127.0.0.1:5000.

## Stack

Python · Flask · pandas · SQLite · GeoJSON

## Auteur

Sébastien Mardaus, BUT Informatique, IUT de Créteil-Vitry.
