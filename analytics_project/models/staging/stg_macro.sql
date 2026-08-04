WITH raw_macro AS (
    SELECT * 
    FROM {{ source('raw', 'raw_macro_data') }}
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
    value AS macro_value
FROM raw_macro
WHERE value IS NOT NULL