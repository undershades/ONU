# controllers/main_controller.py

# importer les modules nécessaires
import io
import csv
import pandas as pd
from flask import Blueprint, render_template, request, Response # pour gérer les routes et les requêtes
from models import data_utils as du                               # pour accéder aux fonctions de manipulation des données

# Créer un Blueprint pour regrouper les routes
# Le Blueprint 'main' gère la route principale de l'application
# Le Blueprint sera enregistré dans l'application principale dans app.py
main = Blueprint('main', __name__)

# Route pour la page d'accueil
@main.route('/home')
def home():
    return render_template('home.html', title="Bienvenue")

# Route principale pour afficher les données
## Il n'y a qu'une seule route qui gère toutes les vues en fonction des paramètres d'URL 'query' et 'view'
## 'query' peut être 'world', 'region', 'top10', 'europe', 'forecast', 'expectancy', 'share' ou 'about'
## 'view' peut être 'table', 'graph' ou 'map' suivant le type de 'query'
## Par défaut, 'query' est 'world' et 'view' est 'table'
@main.route('/')
def index():
    # Récupérer les paramètres d'URL
    query_type = request.args.get('query', 'world') # Par défaut : population mondiale
    view_type = request.args.get('view', 'table')  # Par défaut : tableau

    scale = request.args.get('scale', 1.0, type=float)

    # Récupérer les données selon le type de requête
    # Génération des titres et en-têtes des colonnes du tableau selon le type de requête
    

    # Population mondiale par année
    if query_type == 'world':
        data = du.get_world_population_by_year()
        title = "Population mondiale par année"
        headers = ["Année", "Hommes", "Femmes", "Total"]

    # Migration par pays
    elif query_type == 'migration':
        data = du.get_migration_by_country()
        title = "Migration nette par pays (pour 1 000 habitants)"
        headers = ["Année", "Pays", "Continent", "Taux de migration"]

    # Taux de natalité et mortalité moyens par région et par année
    elif query_type == 'birth_death':
        data = du.get_birth_death_rates_by_region()
        title = "Taux de natalité et mortalité moyens par région et par année"
        headers = ["Année", "Région", "Taux de natalité (‰)", "Taux de mortalité (‰)"]

    # Population par continent (RAJOUTÉ)
    elif query_type == 'continent':
        data = du.get_population_by_continent()
        title = "Population par continent"
        headers = ["Continent", "Année", "Population"]    

    # Ratio Homme/Femme (RAJOUTÉ)
    elif query_type == 'sex_ratio':
        data = du.get_sex_ratio_data()
        title = "Evolution du Ratio Hommes / Femmes"
        headers = ["Année", "Population Masculine", "Population Féminine", "Ratio"]    

    # Population par région et par année
    elif query_type == 'region':
        data = du.get_population_by_region()
        title = "Population par région et par année"
        headers = ["Région", "Année", "Population"]

    # Top 10 des pays les plus peuplés par année
    elif query_type == 'top10':
        data = du.get_top_10_countries()
        title = "Top 10 des pays les plus peuplés par année"
        headers = ["Année", "Pays", "Sous-région", "Région", "Continent", "Population"]

    # Population européenne
    elif query_type == 'europe':
        data = du.get_europe_population_by_year()
        title = "Population des pays d'Europe par année"
        headers = ["Année", "Pays", "Population", "Densité"]

    # Part de la population par pays dans sa région
    elif query_type == 'share':
        data = du.get_country_region_share()
        title = "Part de la population par pays dans sa région"
        headers = ["Région", "Pays", "Année", "Pop. Pays", "Pop. Région", "Part (%)"]

    # Espérance de vie
    elif query_type == 'expectancy':
        data = du.get_life_expectancy_data()
        title = "Espérance de vie à la naissance"
        headers = ["Région", "Pays", "Année", "Espérance de vie (ans)"]

    # Prévisions démographiques
    elif query_type == 'forecast':
        data = du.get_population_forecast()
        title = "Prévisions démographiques (Projection 50 ans)"
        headers = ["Région", "Pays", "Année", "Population Projetée"]

    # Page "A propos"
    elif query_type == 'about':
        data = du.get_about_data()
        title = "Informations sur le projet"
        headers = []

    else: # Type de requête inconnu
        data = []
        title = "Aucune donnée"
        headers = []

    # Génération des représentations selon le type de requête et le type de vue (graphique, carte)
    plot_html = None

    # graphe de la population mondiale par année
    if query_type == 'world' and view_type == 'graph':
        plot_html = du.generate_population_plot()

    # Graphe des migrations (Carte choroplèthe)
    elif query_type == 'migration' and view_type == 'graph':
        plot_html = du.generate_migration_plot(scale_factor=scale)

    # graphe natalité / mortalité par région et par année
    elif query_type == 'birth_death' and view_type == 'graph':
        plot_html = du.generate_birth_death_plot()
 
    # graphe par continent (RAJOUTÉ)
    elif query_type == 'continent' and view_type == 'graph':
        plot_html = du.generate_continent_pie_plot()

    # graphe du ratio H/F (RAJOUTÉ)
    elif query_type == 'sex_ratio' and view_type == 'graph':
        plot_html = du.generate_sex_ratio_plot()        

    # graphe de la population par région et par année
    elif query_type == 'region' and view_type == 'graph':
        plot_html = du.generate_region_plot()

    # graphe du top 10 des pays les plus peuplés
    elif query_type == 'top10' and view_type == 'graph':
        plot_html = du.generate_top_10_bar_plot()

    # graphe de la part de population par pays dans sa région
    elif query_type == 'share' and view_type == 'graph':
        plot_html = du.generate_share_treemap()

    # graphe de l'espérance de vie
    elif query_type == 'expectancy' and view_type == 'graph':
        plot_html = du.generate_life_expectancy_plot()

    # graphe des prévisions démographiques
    elif query_type == 'forecast' and view_type == 'graph':
        plot_html = du.generate_forecast_plot()

    # Carte choroplèthe de la densité de population des pays européens
    elif query_type == 'europe' and view_type == 'dens_map':
        plot_html = du.generate_europe_dens_map()

    # Rendre le template avec les données, le titre, les en-têtes, le type de requête, le type de vue et le graphe (si applicable)
    return render_template(
        'index.html',
        data=data,
        title=title,
        headers=headers,
        query_type=query_type,
        view_type=view_type,
        plot_html=plot_html
    )

# Route pour télécharger les données en CSV
@main.route('/download_csv')
def download_csv():
    # Récupérer le type de requête pour savoir quoi exporter
    query_type = request.args.get('query', 'world')
    
    # Pour l'export, on récupère les données de la même manière que dans index()
    if query_type == 'world':
        data = du.get_world_population_by_year()
        headers = ["Année", "Hommes", "Femmes", "Total"]
    elif query_type == 'continent':
        data = du.get_population_by_continent()
        headers = ["Continent", "Année", "Population"]
    elif query_type == 'sex_ratio':
        data = du.get_sex_ratio_data()
        headers = ["Année", "Population Masculine", "Population Féminine", "Ratio"]
    elif query_type == 'migration':
        data = du.get_migration_by_country()
        headers = ["Année", "Pays", "Continent", "Taux de migration"]
    elif query_type == 'birth_death':
        data = du.get_birth_death_rates_by_region()
        headers = ["Année", "Région", "Taux de natalité (‰)", "Taux de mortalité (‰)"]
    elif query_type == 'region':
        data = du.get_population_by_region()
        headers = ["Région", "Année", "Population"]
    elif query_type == 'top10':
        data = du.get_top_10_countries()
        headers = ["Année", "Pays", "Sous-région", "Région", "Continent", "Population"]
    elif query_type == 'europe':
        data = du.get_europe_population_by_year()
        headers = ["Année", "Pays", "Population", "Densité"]
    elif query_type == 'share':
        data = du.get_country_region_share()
        headers = ["Région", "Pays", "Année", "Pop. Pays", "Pop. Région", "Part (%)"]
    elif query_type == 'expectancy':
        data = du.get_life_expectancy_data()
        headers = ["Région", "Pays", "Année", "Espérance de vie (ans)"]
    elif query_type == 'forecast':
        data = du.get_population_forecast()
        headers = ["Région", "Pays", "Année", "Population Projetée"]
    else:
        return "Erreur : type de données inconnu", 400

    # Création du fichier CSV en mémoire
    output = io.StringIO()
    writer = csv.writer(output, delimiter=';') 
    writer.writerow(headers)
    writer.writerows(data)
    
    output.seek(0)
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-disposition": f"attachment; filename=export_{query_type}.csv"}
    )

# Route pour télécharger les données en Excel
@main.route('/download_excel')
def download_excel():
    query_type = request.args.get('query', 'world')
    
    # Même logique de récupération que pour le CSV
    if query_type == 'world':
        data = du.get_world_population_by_year()
        headers = ["Année", "Hommes", "Femmes", "Total"]
    elif query_type == 'continent':
        data = du.get_population_by_continent()
        headers = ["Continent", "Année", "Population"]
    elif query_type == 'sex_ratio':
        data = du.get_sex_ratio_data()
        headers = ["Année", "Population Masculine", "Population Féminine", "Ratio"]
    elif query_type == 'migration':
        data = du.get_migration_by_country()
        headers = ["Année", "Pays", "Continent", "Taux de migration"]
    elif query_type == 'birth_death':
        data = du.get_birth_death_rates_by_region()
        headers = ["Année", "Région", "Taux de natalité (‰)", "Taux de mortalité (‰)"]
    elif query_type == 'region':
        data = du.get_population_by_region()
        headers = ["Région", "Année", "Population"]
    elif query_type == 'top10':
        data = du.get_top_10_countries()
        headers = ["Année", "Pays", "Sous-région", "Région", "Continent", "Population"]
    elif query_type == 'europe':
        data = du.get_europe_population_by_year()
        headers = ["Année", "Pays", "Population", "Densité"]
    elif query_type == 'share':
        data = du.get_country_region_share()
        headers = ["Région", "Pays", "Année", "Pop. Pays", "Pop. Région", "Part (%)"]
    elif query_type == 'expectancy':
        data = du.get_life_expectancy_data()
        headers = ["Région", "Pays", "Année", "Espérance de vie (ans)"]
    elif query_type == 'forecast':
        data = du.get_population_forecast()
        headers = ["Région", "Pays", "Année", "Population Projetée"]
    else:
        return "Erreur : type de données inconnu", 400

    # Création du DataFrame et du fichier Excel
    df = pd.DataFrame(data, columns=headers)
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Données')
    
    output.seek(0)
    return Response(
        output.getvalue(),
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-disposition": f"attachment; filename=export_{query_type}.xlsx"}
    )