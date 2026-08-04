SELECT 
    area_code,
    item_code,
    element_name,
    year,
    unit,
    crop_value
FROM {{ ref('stg_crop') }}