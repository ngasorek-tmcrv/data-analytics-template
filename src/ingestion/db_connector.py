"""
db_connector.py
Handles SQL Server connections using config/config.yaml settings.
"""

import pyodbc
import sqlalchemy
import pandas as pd
import yaml
from pathlib import Path


def load_config(config_path: str = "config/config.yaml") -> dict:
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


def get_connection_string(config: dict) -> str:
    db = config["database"]
    if db.get("trusted_connection", True):
        return (
            f"DRIVER={{{db['driver']}}};"
            f"SERVER={db['server']};"
            f"DATABASE={db['database']};"
            f"Trusted_Connection=yes;"
        )
    else:
        return (
            f"DRIVER={{{db['driver']}}};"
            f"SERVER={db['server']};"
            f"DATABASE={db['database']};"
            f"UID={db['username']};"
            f"PWD={db['password']};"
        )


def get_engine(config: dict):
    conn_str = get_connection_string(config)
    return sqlalchemy.create_engine(
        f"mssql+pyodbc:///?odbc_connect={conn_str}"
    )


def run_query(sql: str, config_path: str = "config/config.yaml") -> pd.DataFrame:
    """Run a SQL query and return results as a DataFrame."""
    config = load_config(config_path)
    engine = get_engine(config)
    with engine.connect() as conn:
        return pd.read_sql(sql, conn)


def run_query_from_file(sql_file: str, config_path: str = "config/config.yaml") -> pd.DataFrame:
    """Load a .sql file and run it, returning a DataFrame."""
    sql = Path(sql_file).read_text()
    return run_query(sql, config_path)
