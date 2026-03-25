"""
cleaner.py
Common data cleaning utilities for analytics projects.
"""

import pandas as pd
from pathlib import Path


def load_processed(filename: str, processed_dir: str = "data/processed") -> pd.DataFrame:
    return pd.read_csv(Path(processed_dir) / filename)


def drop_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)
    df = df.drop_duplicates()
    print(f"  Removed {before - len(df)} duplicate rows")
    return df


def strip_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    str_cols = df.select_dtypes(include="object").columns
    df[str_cols] = df[str_cols].apply(lambda col: col.str.strip())
    return df


def normalize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Lowercase and replace spaces with underscores in column names."""
    df.columns = [c.lower().replace(" ", "_") for c in df.columns]
    return df


def fill_missing(df: pd.DataFrame, strategy: str = "none") -> pd.DataFrame:
    """
    Fill missing values.
    strategy options: 'none' (leave as-is), 'zero', 'mean', 'forward_fill'
    """
    if strategy == "zero":
        return df.fillna(0)
    elif strategy == "mean":
        num_cols = df.select_dtypes(include="number").columns
        df[num_cols] = df[num_cols].fillna(df[num_cols].mean())
    elif strategy == "forward_fill":
        return df.ffill()
    return df


def run_standard_cleaning(df: pd.DataFrame) -> pd.DataFrame:
    """Apply the full standard cleaning pipeline."""
    df = normalize_column_names(df)
    df = strip_whitespace(df)
    df = drop_duplicates(df)
    return df
