SELECT 
    area_code,
    year,
    item_code,
    item_name,
    element_name,
    unit,
    macro_value
FROM {{ ref('stg_macro') }}