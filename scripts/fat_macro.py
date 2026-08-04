"""
ETL - Macro Economic Indicators

Input:
    data/raw/macro.csv

Output:
    data/processed/fact_macro.csv
"""

from config import MACRO_RAW, FACT_MACRO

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
    "item",
    "year",
    "value"
]

# ==========================================================
# Load dataset
# ==========================================================

logger.info("Loading macro dataset...")

df = load_csv(MACRO_RAW)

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
# Pivot
# ==========================================================

logger.info("Building macro fact table...")

fact = (

    df.pivot_table(

        index=[
            "area",
            "area_code",
            "area_code_m49",
            "year"
        ],

        columns="item",

        values="value",

        aggfunc="first"

    )

    .reset_index()

)

fact.columns.name = None

# ==========================================================
# Rename columns
# ==========================================================

fact = fact.rename(columns={

    "area": "country",

    "Gross Domestic Product":
        "gross_domestic_product",

    "Gross Fixed Capital Formation":
        "gross_fixed_capital_formation",

    "Gross National Income":
        "gross_national_income",

    "Gross Output (Agriculture)":
        "gross_output_agriculture",

    "Gross Output (Agriculture, Forestry and Fishing)":
        "gross_output_agriculture_forestry_fishing",

    "Value Added (Agriculture)":
        "value_added_agriculture",

    "Value Added (Agriculture, Forestry and Fishing)":
        "value_added_agriculture_forestry_fishing",

    "Value Added (Manufacture of food and beverages)":
        "value_added_food_beverages",

    "Value Added (Manufacture of food, beverages and tobacco products)":
        "value_added_food_beverages_tobacco",

    "Value Added (Manufacture of tobacco products)":
        "value_added_tobacco",

    "Value Added (Total Manufacturing)":
        "value_added_total_manufacturing"

})

# ==========================================================
# Column order
# ==========================================================

fact = fact[

    [

        "area_code",

        "area_code_m49",

        "country",

        "year",

        "gross_domestic_product",

        "gross_fixed_capital_formation",

        "gross_national_income",

        "gross_output_agriculture",

        "gross_output_agriculture_forestry_fishing",

        "value_added_agriculture",

        "value_added_agriculture_forestry_fishing",

        "value_added_food_beverages",

        "value_added_food_beverages_tobacco",

        "value_added_tobacco",

        "value_added_total_manufacturing"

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

    FACT_MACRO

)

logger.info("Macro ETL completed successfully.")