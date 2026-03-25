"""
export_to_excel.py
Export one or more DataFrames to a formatted Excel workbook.
"""

import pandas as pd
from pathlib import Path
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


def export_dataframes(
    dataframes: dict,  # {"Sheet Name": df}
    output_path: str,
    auto_format: bool = True,
):
    """
    Write multiple DataFrames to sheets in one Excel file with optional auto-formatting.

    Example:
        export_dataframes(
            {"Sales": sales_df, "Summary": summary_df},
            "data/exports/monthly_report.xlsx"
        )
    """
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        for sheet_name, df in dataframes.items():
            df.to_excel(writer, sheet_name=sheet_name, index=False)

            if auto_format:
                ws = writer.sheets[sheet_name]
                _apply_header_format(ws, df)
                _auto_column_width(ws, df)

    print(f"Exported to: {output_path}")


def _apply_header_format(ws, df):
    header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")


def _auto_column_width(ws, df):
    for i, col in enumerate(df.columns, 1):
        max_len = max(len(str(col)), df[col].astype(str).str.len().max())
        ws.column_dimensions[get_column_letter(i)].width = min(max_len + 4, 50)
