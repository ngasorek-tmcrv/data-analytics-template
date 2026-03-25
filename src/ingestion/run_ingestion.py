"""
run_ingestion.py
Entry point for pulling data from SQL and saving to data/processed/.
Edit the QUERIES dict to add your own queries.
"""

import os
from pathlib import Path
from db_connector import run_query_from_file, load_config

QUERIES = {
    # "output_filename": "path/to/query.sql"
    "sample_output": "sql/queries/sample_query.sql",
}


def main():
    config = load_config()
    output_dir = Path(config["paths"]["processed_data"])
    output_dir.mkdir(parents=True, exist_ok=True)

    for name, sql_file in QUERIES.items():
        print(f"Running: {sql_file}")
        df = run_query_from_file(sql_file)
        out_path = output_dir / f"{name}.csv"
        df.to_csv(out_path, index=False)
        print(f"  Saved {len(df)} rows to {out_path}")


if __name__ == "__main__":
    main()
