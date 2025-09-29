from __future__ import annotations
import argparse
import yaml

from core.data_loader import load_csv_safely
from core.cleaning import clean_dataframe
from core.excel_formatter import format_workbook
from core.exporter import export_to_excel

def load_config(config_path: str | None) -> dict: 
    """Load YAML config and shallow-merge with defaults"""
    default_cfg = {
        "header": {"snake_case": True, "strip": True},
        "cleaning": {
            "trim_whitespace": True,
            "remove_duplicates": False,
            "date_columns": [],
            "date_format": "%Y-%m-%d"
        },
        "export": {"include_timestamp": False, "timestamp_fmt": "%Y-%m-%d_%H%M%S"},
        "excel_format": {
            "enable": True,
            "freeze_top_row": True,
            "bold_header": True,
            "autofit_columns": True
        }
    }
    if not config_path:
        return default_cfg
    with open(config_path, "r", encoding="utf-8") as f:
        user_cfg = yaml.safe_load(f) | {} 
        for k, v in user_cfg.items():
            if isinstance(v, dict) and k in default_cfg:
                default_cfg[k].update(v)
            else:
                default_cfg[k] = v
        return default_cfg

def parse_args():
    p = argparse.ArgumentParser(description="CSV -> Clean Excel Converter")
    p.add_argument("--input", required=True, help="Path to raw CSV")
    p.add_argument("--output", required=True, help="Path to clean Excel (.xlsx)")
    p.add_argument("--no-format", action="store_true", help="Disable Excel styling")
    p.add_argument("--dedupe", action="store_true", help="Enable duplicate removal")
    p.add_argument("--config", help="Path to config.yaml", default=None)
    return p.parse_args()

def main():
    args = parse_args()
    cfg = load_config(args.config)

    # CLI switches override config
    if args.dedupe:
        cfg.setdefault("cleaning", {}).update({"remove_duplicates": True})
    if args.no_format:
        cfg.setdefault("excel_format",{}).update({"enable": False})
    
    df = load_csv_safely(args.input)
    df_clean = clean_dataframe(df, cfg)

    output_path = export_to_excel(
        df_clean,
        args.output,
        include_timestamp=cfg["export"].get("include_timestamp", False),
        timestamp_fmt=cfg["export"].get("timestamp_fmt", "%Y%m%d_%H%M%S")
    )

    if cfg["excel_format"].get("enable", True):
        format_workbook(
            output_path,
            bold_header=cfg["excel_format"].get("bold_header", True),
            freeze_top_row=cfg["excel_format"].get("freeze_top_row", True),
            autofit_columns=cfg["excel_format"].get("autofit_columns", True),
            date_format=cfg["cleaning"].get("date_format", "%Y-%m-%d")
        )
    
    print(f"Saved: {output_path}")

if __name__ == "__main__":
    main()