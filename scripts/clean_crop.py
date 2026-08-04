"""
ETL - Crop Production Dataset

Input :
    data/raw/crop_production.csv

Output :
    data/processed/fact_crop_production.csv
"""

from config import CROP_RAW, FACT_CROP

from utils import (
    load_csv,
    standardize_columns,
    clean_code_columns,
    convert_numeric_columns,
    convert_integer_columns,
    remove_duplicates,
    validate_dataframe,
    dataset_summary,
    save_csv,
    logger,
)

import pandas as pd


# ============================================================
# Required columns
# ============================================================

REQUIRED_COLUMNS = [
    "area",
    "area_code",
    "area_code_m49",
    "item",
    "item_code",
    "item_code_cpc",
    "element",
    "element_code",
    "year",
    "unit",
    "value"
]


# ============================================================
# Load dataset
# ============================================================

logger.info("Loading crop production dataset...")

df = load_csv(CROP_RAW)

df = standardize_columns(df)

validate_dataframe(df, REQUIRED_COLUMNS)


# ============================================================
# Clean country/crop codes
# ============================================================

df = clean_code_columns(
    df,
    [
        "area_code_m49",
        "item_code_cpc"
    ]
)


# ============================================================
# Convert data types
# ============================================================

df = convert_integer_columns(
    df,
    [
        "year",
        "area_code",
        "item_code",
        "element_code"
    ]
)

df = convert_numeric_columns(
    df,
    [
        "value"
    ]
)


# ============================================================
# Remove duplicates
# ============================================================

df = remove_duplicates(df)


# ============================================================
# Remove rows without value
# ============================================================

df = df.dropna(subset=["value"])


# ============================================================
# Keep only useful elements
# ============================================================

wanted = [
    "Production",
    "Yield",
    "Area harvested"
]

df = df[df["element"].isin(wanted)]


# ============================================================
# Pivot
# ============================================================

logger.info("Creating fact table...")

fact = (

    df.pivot_table(

        index=[

            "area",
            "area_code",
            "area_code_m49",

            "item",
            "item_code",
            "item_code_cpc",

            "year"

        ],

        columns="element",

        values="value",

        aggfunc="first"

    )

    .reset_index()

)


fact.columns.name = None


# ============================================================
# Rename columns
# ============================================================

fact = fact.rename(

    columns={

        "area": "country",

        "item": "crop",

        "Production": "production",

        "Yield": "yield",

        "Area harvested": "area_harvested"

    }

)


# ============================================================
# Reorder columns
# ============================================================

fact = fact[

    [

        "country",
        "area_code",
        "area_code_m49",

        "crop",
        "item_code",
        "item_code_cpc",

        "year",

        "production",
        "yield",
        "area_harvested"

    ]

]


# ============================================================
# Sort
# ============================================================

fact = fact.sort_values(

    [

        "country",

        "crop",

        "year"

    ]

)


# ============================================================
# Dataset summary
# ============================================================

dataset_summary(fact)


# ============================================================
# Save
# ============================================================

save_csv(

    fact,

    FACT_CROP

)


logger.info("Crop ETL completed successfully.")