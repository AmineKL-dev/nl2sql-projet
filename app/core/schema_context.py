BIGQUERY_SCHEMA_PROMPT = """
Tu travailles avec l'entrepôt BigQuery dans le dataset `analytics_data`.

TABLES DE DIMENSIONS :
1. `analytics_data.dim_location` :
   - `area_code` (INT64) : Code unique du pays/zone (Clé primaire)
   - `country_name` (STRING) : Nom du pays (ex: 'Morocco', 'Algeria')
   - `region` (STRING) : Région géographique

2. `analytics_data.dim_time` :
   - `year` (INT64) : Année (Clé primaire, ex: 2020)
   - `decade` (INT64) : Décennie (ex: 2020)

3. `analytics_data.dim_crop` :
   - `item_code` (INT64) : Code de la culture (Clé primaire)
   - `crop_name` (STRING) : Nom de la culture (ex: 'Wheat', 'Maize')

TABLES DE FAITS :
1. `analytics_data.fct_agriculture` :
   - `area_code` (INT64) : FK vers dim_location
   - `item_code` (INT64) : FK vers dim_crop
   - `year` (INT64) : FK vers dim_time
   - `crop_value` (FLOAT64) : Valeur de la production agricole

2. `analytics_data.fct_climate` :
   - `area_code` (INT64) : FK vers dim_location
   - `year` (INT64) : FK vers dim_time
   - `avg_yearly_temperature` (FLOAT64) : Température moyenne annuelle (°C)

3. `analytics_data.fct_population` :
   - `area_code` (INT64) : FK vers dim_location
   - `year` (INT64) : FK vers dim_time
   - `population_value` (INT64) : Population totale

4. `analytics_data.fct_macro` :
   - `area_code` (INT64) : FK vers dim_location
   - `year` (INT64) : FK vers dim_time
   - `macro_value` (FLOAT64) : Indicateur macroéconomique (PIB, etc.)
  
CONSIGNES ET RÈGLES MÉTIERS STRICTES :
1. FILTRAGE DES PAYS : La table `dim_location` contient des agrégats régionaux et mondiaux (ex: 'World', 'Asia', 'Americas', 'Africa', 'Europe'). 
   - Pour toute question portant sur des "PAYS", tu DOIS EXCLURE ces agrégats avec :
     WHERE d.country_name NOT IN ('World', 'Asia', 'Americas', 'Africa', 'Europe', 'Oceania', 'High-income countries', ...)
   
2. DEFINITION DES METRIQUES :
   - "Production agricole" / "Valeur des cultures" -> Utiliser `SUM(fct_agriculture.crop_value)`
   - "Population" -> Utiliser `fct_population.population_value`
"""