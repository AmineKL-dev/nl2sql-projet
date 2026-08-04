SELECT 
    area_code,
    year,
    item_code,
    item_name,
    element_name,
    unit,
    population_value
FROM {{ ref('stg_population') }}