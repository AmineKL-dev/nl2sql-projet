"""
Common ETL utility functions.

Author: Amine
Project: Agri NL2SQL
"""

from pathlib import Path
import logging
import pandas as pd


# ===========================================================
# LOGGER
# ===========================================================

def configure_logger():

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )

    return logging.getLogger("ETL")


logger = configure_logger()


# ===========================================================
# CSV
# ===========================================================

def load_csv(path: Path) -> pd.DataFrame:
    """
    Read CSV safely.
    """

    logger.info(f"Loading {path.name}")

    df = pd.read_csv(
        path,
        low_memory=False
    )

    logger.info(f"{len(df):,} rows loaded")

    return df


# ===========================================================
# COLUMN NAMES
# ===========================================================

def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize column names.
    """

    columns = {}

    for col in df.columns:

        new = (
            col.lower()
               .replace(" ", "_")
               .replace("(", "")
               .replace(")", "")
               .replace("-", "_")
               .replace(".", "")
        )

        columns[col] = new

    df = df.rename(columns=columns)

    return df


# ===========================================================
# REMOVE QUOTES
# ===========================================================

def clean_code_columns(df, columns):

    for col in columns:

        if col in df.columns:

            df[col] = (
                df[col]
                .astype(str)
                .str.replace("'", "", regex=False)
                .str.strip()
            )

    return df


# ===========================================================
# NUMERIC
# ===========================================================

def convert_numeric_columns(df, columns):

    for col in columns:

        if col in df.columns:

            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

    return df


# ===========================================================
# DATES
# ===========================================================

def convert_integer_columns(df, columns):

    for col in columns:

        if col in df.columns:

            df[col] = (
                pd.to_numeric(
                    df[col],
                    errors="coerce"
                )
                .astype("Int64")
            )

    return df


# ===========================================================
# DUPLICATES
# ===========================================================

def remove_duplicates(df):

    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    logger.info(f"Removed {before-after} duplicates")

    return df


# ===========================================================
# NULL REPORT
# ===========================================================

def missing_values_report(df):

    report = (
        df
        .isna()
        .sum()
        .sort_values(ascending=False)
    )

    return report


# ===========================================================
# DATASET SUMMARY
# ===========================================================

def dataset_summary(df):

    logger.info("=" * 60)

    logger.info(f"Rows : {len(df):,}")

    logger.info(f"Columns : {len(df.columns)}")

    logger.info(df.dtypes)

    logger.info("=" * 60)


# ===========================================================
# VALIDATION
# ===========================================================

def validate_dataframe(
    df,
    required_columns
):

    missing = []

    for col in required_columns:

        if col not in df.columns:

            missing.append(col)

    if missing:

        raise ValueError(
            f"Missing columns : {missing}"
        )

    logger.info("Validation OK")


# ===========================================================
# SAVE
# ===========================================================

def save_csv(
    df,
    output_path
):

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(
        output_path,
        index=False
    )

    logger.info(
        f"Saved -> {output_path}"
    )


# ===========================================================
# INFO
# ===========================================================

def unique_values(df, column):

    if column not in df.columns:
        return None

    return (
        df[column]
        .dropna()
        .unique()
    )


def print_separator():

    print("=" * 80)