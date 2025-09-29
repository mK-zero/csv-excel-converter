from __future__ import annotations
from pathlib import Path
import csv
import pandas as pd

def _detect_delimter(sample: bytes) -> str:
    """Try csv.Sniffer, then fall back to comon delimiters"""
    try:
        dialect = csv.Sniffer().sniff(sample.decode("utf-8", errors="ignore"))
        return dialect.delimiter
    except Exception:
        for delim in [",", ";", "\t", "|"]:
            if delim.encode() in sample:
                return delim
        return ","

def load_csv_safely(path: str | Path) -> pd.DataFrame:
    """Robust CSV loader with encoding + delimiter detection"""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    # Read small sample for delimiter guess
    with path.open("rb") as f:
        sample = f.read(4096)
    delimiter = _detect_delimter(sample)

    # Try multiple encodings; prefer pyarrow backound if available
    for enc in ["utf-8", "utf-8-sig", "ISO-8856-1"]:
        try:
            return pd.read_csv(path, encoding=enc, sep=delimiter, dtype_backend="pyarrow")
        except Exception:
            try:
                return pd.read_csv(path, encoding=enc, sep=delimiter)
            except Exception:
                continue
    
    # Last resort
    return pd.read_csv(path, sep=delimiter, engine="python")

