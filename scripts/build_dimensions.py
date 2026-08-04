"""
Build dimensions from processed fact tables.
"""

from config import (
    FACT_CROP,
    FACT_POPULATION,
    FACT_MACRO,
    FACT_TEMPERATURE,
    DIM_COUNTRY,
    DIM_CROP,
    DIM_DATE
)

from utils import (
    load_csv,
    save_csv,
    logger
)

import pandas as pd

# =====================================================
# Load facts
# =====================================================

logger.info("Loading fact tables...")

crop = load_csv(FACT_CROP)

population = load_csv(FACT_POPULATION)

macro = load_csv(FACT_MACRO)

temperature = load_csv(FACT_TEMPERATURE)
logger.info("Building dim_country...")

country = pd.concat([

    crop[
        [
            "area_code",
            "area_code_m49",
            "country"
        ]
    ],

    population[
        [
            "area_code",
            "area_code_m49",
            "country"
        ]
    ],

    macro[
        [
            "area_code",
            "area_code_m49",
            "country"
        ]
    ],

    temperature[
        [
            "area_code",
            "area_code_m49",
            "country"
        ]
    ]

])

country = (

    country

    .drop_duplicates()

    .sort_values("country")

    .reset_index(drop=True)

)

save_csv(

    country,

    DIM_COUNTRY

)

logger.info("Building dim_crop...")

crop_dim = (

    crop[

        [

            "item_code",

            "item_code_cpc",

            "crop"

        ]

    ]

    .drop_duplicates()

    .sort_values("crop")

    .reset_index(drop=True)

)

save_csv(

    crop_dim,

    DIM_CROP

)

years = pd.concat([

    crop[["year"]],

    population[["year"]],

    macro[["year"]],

    temperature[["year"]]

])

years = (

    years

    .drop_duplicates()

    .sort_values("year")

)

years["decade"] = (

    years["year"] // 10

) * 10

years["century"] = (

    (years["year"] - 1) // 100

) + 1

years["is_21st_century"] = years["century"] == 21

save_csv(

    years,

    DIM_DATE

)

logger.info("Dimensions created successfully.")