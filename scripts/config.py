"""
Global configuration for the ETL pipeline.
"""

from pathlib import Path

# ------------------------------------------------------------------
# Project root
# ------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------
# Data folders
# ------------------------------------------------------------------

RAW_DATA = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA = PROJECT_ROOT / "data" / "processed"

# ------------------------------------------------------------------
# Raw datasets
# ------------------------------------------------------------------

CROP_RAW = RAW_DATA / "crop_production.csv"
POPULATION_RAW = RAW_DATA / "population.csv"
MACRO_RAW = RAW_DATA / "macro.csv"
TEMPERATURE_RAW = RAW_DATA / "temperature.csv"

# ------------------------------------------------------------------
# Processed datasets
# ------------------------------------------------------------------

FACT_CROP = PROCESSED_DATA / "fact_crop_production.csv"
FACT_POPULATION = PROCESSED_DATA / "fact_population.csv"
FACT_MACRO = PROCESSED_DATA / "fact_macro.csv"
FACT_TEMPERATURE = PROCESSED_DATA / "fact_temperature.csv"

DIM_COUNTRY = PROCESSED_DATA / "dim_country.csv"
DIM_CROP = PROCESSED_DATA / "dim_crop.csv"
DIM_DATE = PROCESSED_DATA / "dim_date.csv"

# ------------------------------------------------------------------
# Create folders automatically
# ------------------------------------------------------------------

RAW_DATA.mkdir(parents=True, exist_ok=True)
PROCESSED_DATA.mkdir(parents=True, exist_ok=True)