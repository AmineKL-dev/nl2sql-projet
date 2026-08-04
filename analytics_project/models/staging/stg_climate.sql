WITH raw_climate AS (
    SELECT * 
    FROM {{ source('raw', 'raw_climate_data') }}
)

SELECT 
    area_code,
    area_code_m49,
    area AS country_name,
    year,
    -- On corrige la faute de frappe "elemnt" en renommant la colonne
    elemnt AS element_name,
    unit,
    -- On calcule la moyenne de la valeur (température) pour l'année
    AVG(value) AS avg_yearly_temperature
FROM raw_climate
-- On s'assure de ne prendre que les lignes de changement de température
WHERE elemnt = 'Temperature change' 
GROUP BY 
    area_code,
    area_code_m49,
    country_name,
    year,
    element_name,
    unit