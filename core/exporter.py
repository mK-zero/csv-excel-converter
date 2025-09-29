from __future__ import annotations
from pathlib import Path
import pandas as pd
from datetime import datetime

def _with_timestamp(path: Path, fmt: str) -> Path:
    stamp = datetime.now().strftime(fmt)
    return path.with_stem(f"{path.stem}_{stamp}")

def export_to_excel(df: pd.DataFrame, 
        output_path: str, 
        include_timestamp: bool = False, 
        timestamp_fmt: str = "%Y%m%d_%H%M%S") -> str:
    """Write DataFrame to Excel using openpyxl (compatible with formatter)"""
    