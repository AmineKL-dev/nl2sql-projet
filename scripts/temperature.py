"""
ETL - Temperature Dataset

Input:
    data/raw/temperature.csv

Output:
    data/processed/fact_temperature.csv
"""

from config import TEMPERATURE_RAW, FACT_TEMPERATURE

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

# ==========================================================
# Required columns
# ==========================================================

REQUIRED_COLUMNS = [
    "area",
    "area_code",
    "area_code_m49",
    "months",
    "element",
    "year",
    "value"
]

# ==========================================================
# Load dataset
# ==========================================================

logger.info("Loading temperature dataset...")

df = load_csv(TEMPERATURE_RAW)

df = standardize_columns(df)

validate_dataframe(df, REQUIRED_COLUMNS)

# ==========================================================
# Clean codes
# ==========================================================

df = clean_code_columns(
    df,
    [
        "area_code_m49"
    ]
)

# ==========================================================
# Convert types
# ==========================================================

df = convert_integer_columns(
    df,
    [
        "area_code",
        "year"
    ]
)

df = convert_numeric_columns(
    df,
    [
        "value"
    ]
)

# ==========================================================
# Remove duplicates
# ==========================================================

df = remove_duplicates(df)

# ==========================================================
# Remove missing values
# ==========================================================

df = df.dropna(subset=["value"])

# ==========================================================
# Keep only supported indicators
# ==========================================================

wanted = [
    "Temperature change",
    "Standard Deviation"
]

df = df[df["element"].isin(wanted)]

# ==========================================================
# Pivot
# ==========================================================

logger.info("Building temperature fact table...")

fact = (

    df.pivot_table(

        index=[

            "area",

            "area_code",

            "area_code_m49",

            "months",

            "year"

        ],

        columns="element",

        values="value",

        aggfunc="first"

    )

    .reset_index()

)

fact.columns.name = None

# ==========================================================
# Rename columns
# ==========================================================

fact = fact.rename(

    columns={

        "area": "country",

        "months": "month",

        "Temperature change": "temperature_change",

        "Standard Deviation": "temperature_std"

    }

)

# ==========================================================
# Month ordering
# ==========================================================

month_order = {

    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12,

    "Dec–Jan–Feb": 13,
    "Mar–Apr–May": 14,
    "Jun–Jul–Aug": 15,
    "Sep–Oct–Nov": 16,

    "Meteorological year": 17

}

fact["month_order"] = fact["month"].map(month_order)

# ==========================================================
# Column order
# ==========================================================

fact = fact[

    [

        "area_code",

        "area_code_m49",

        "country",

        "year",

        "month",

        "month_order",

        "temperature_change",

        "temperature_std"

    ]

]

# ==========================================================
# Sort
# ==========================================================

fact = fact.sort_values(

    [

        "country",

        "year",

        "month_order"

    ]

)

# ==========================================================
# Summary
# ==========================================================

dataset_summary(fact)

# ==========================================================
# Save
# ==========================================================

save_csv(

    fact,

    FACT_TEMPERATURE

)

logger.info("Temperature ETL completed successfully.")