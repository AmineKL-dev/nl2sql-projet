WITH all_years AS (
    SELECT year FROM {{ ref('stg_crop') }}
    UNION DISTINCT
    SELECT year FROM {{ ref('stg_climate') }}
    UNION DISTINCT
    SELECT year FROM {{ ref('stg_population') }}
    UNION DISTINCT
    SELECT year FROM {{ ref('stg_macro') }}
)

SELECT 
    year,
    -- On calcule automatiquement la décennie (ex: 1974 devient 1970)
    CAST(FLOOR(year / 10) * 10 AS INT64) AS decade
FROM all_years
WHERE year IS NOT NULL
ORDER BY year