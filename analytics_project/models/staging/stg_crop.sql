WITH raw_crop AS (
    SELECT * 
    FROM {{ source('raw', 'raw_crop_data') }}
)

SELECT 
    area_code,
    area_code_m49,
    area AS country_name,
    item_code,
    item AS crop_name,
    element_code,
    element AS element_name,
    year,
    unit,
    value AS crop_value
FROM raw_crop
-- On s'assure d'exclure les lignes où la valeur est nulle pour ne pas fausser les calculs
WHERE value IS NOT NULL