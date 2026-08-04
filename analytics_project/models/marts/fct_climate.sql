SELECT 
    area_code,
    year,
    element_name,
    unit,
    avg_yearly_temperature
FROM {{ ref('stg_climate') }}