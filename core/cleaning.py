from __future__ import annotations
import re
import pandas as pd

def _snake_case(name: str) -> str:
    """Convert arbitrary header to snake_case"""
    name = re.sub(r"[^0-9a-zA-Z]+", "_", name.strip())
    name = re.sub(r"_+", "_", name).strip("_")
    return name.lower()

def normalize_headers(df: pd.DataFrame, snake_case: bool = True, strip: bool = True) -> pd.DataFrame:
    cols = []
    for c indf.columns:
        new = c
        if isinstance(new, str):
            if strip:
                new = new.strip()
            elif snake_case:
                new = _snake_case(new)
            else:
                break
        cols.append(new)
    df = df.copy()
    df.columns = cols
    return df

def trim_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    """Trim leading/trailing spaces from string columns"""

def parse_dates(df: pd.DataFrame, date_columns: list[str] | None = None) -> pd.DataFrame:
    """Parse date-like columns using pandas.to_datetime (best-effort)"""

def drop_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    return df.drop_duplicates()

def clean_dataframe(df: pd.DataFrame, cfg: dict | None = None) -> pd.DataFrame:
    """Orchestrate the cleaning pipeline based on config"""

