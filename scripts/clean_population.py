"""
ETL - Population Dataset

Input:
    data/raw/population.csv

Output:
    data/processed/fact_population.csv
"""

from config import POPULATION_RAW, FACT_POPULATION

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
    "element",
    "year",
    "value"
]

# ==========================================================
# Load dataset
# ==========================================================

logger.info("Loading population dataset...")

df = load_csv(POPULATION_RAW)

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
# Remove null values
# ==========================================================

df = df.dropna(subset=["value"])

# ==========================================================
# Keep only useful indicators
# ==========================================================

wanted = [

    "Total Population - Both sexes",

    "Total Population - Male",

    "Total Population - Female",

    "Urban population",

    "Rural population"

]

df = df[df["element"].isin(wanted)]

# ==========================================================
# Pivot
# ==========================================================

logger.info("Building population fact table...")

fact = (

    df.pivot_table(

        index=[

            "area",

            "area_code",

            "area_code_m49",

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

        "Total Population - Both sexes": "population_total",

        "Total Population - Male": "population_male",

        "Total Population - Female": "population_female",

        "Urban population": "urban_population",

        "Rural population": "rural_population"

    }

)

# ==========================================================
# Column order
# ==========================================================

fact = fact[

    [

        "area_code",

        "area_code_m49",

        "country",

        "year",

        "population_total",

        "population_male",

        "population_female",

        "urban_population",

        "rural_population"

    ]

]

# ==========================================================
# Sort
# ==========================================================

fact = fact.sort_values(

    [

        "country",

        "year"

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

    FACT_POPULATION

)

logger.info("Population ETL completed successfully.")