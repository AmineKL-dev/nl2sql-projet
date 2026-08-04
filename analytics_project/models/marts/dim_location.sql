WITH all_locations AS (
    SELECT area_code, area_code_m49, country_name FROM {{ ref('stg_crop') }}
    UNION DISTINCT
    SELECT area_code, area_code_m49, country_name FROM {{ ref('stg_climate') }}
    UNION DISTINCT
    SELECT area_code, area_code_m49, country_name FROM {{ ref('stg_population') }}
    UNION DISTINCT
    SELECT area_code, area_code_m49, country_name FROM {{ ref('stg_macro') }}
)

SELECT 
    area_code,
    area_code_m49,
    country_name
FROM all_locations
-- Le WHERE garantit qu'on ne garde que les données valides
WHERE area_code IS NOT NULL