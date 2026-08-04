


WITH raw_population AS (
    SELECT * 
    FROM {{ source('raw', 'raw_population_data') }}
)

SELECT 
    area_code,
    area_code_m49,
    area AS country_name,
    item_code,
    item AS item_name,
    element_code,
    element AS element_name,
    year,
    unit,
    value AS population_value
FROM raw_population
WHERE value IS NOT NULL