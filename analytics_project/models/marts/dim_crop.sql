WITH unique_crops AS (
    SELECT DISTINCT
        item_code,
        crop_name
    FROM {{ ref('stg_crop') }}
)

SELECT
    item_code,
    crop_name
FROM unique_crops
WHERE item_code IS NOT NULL
ORDER BY crop_name