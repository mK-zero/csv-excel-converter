from __future__ import annotations
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment
from openpyxl.utils import get_column_letter

def _compute_width(cell_value) -> int:
    """Heuristic to estimate column width"""

def format_workbook(
        path: str,
        bold_header: bool = True,
        freeze_top_row: bool = True,
        autofit_columns: bool = True,
        date_format: str = "%Y-%m-%d") -> None:
    """Apply simple, professional formatting to the Excel file"""

