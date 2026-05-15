import os

import mysql.connector
import pandas as pd


def get_mysql_config(
    host: str | None = None,
    port: int | None = None,
    user: str | None = None,
    password: str | None = None,
    database: str | None = None,
) -> dict:
    """Build MySQL connection config from explicit values or environment variables."""
    host = host or os.getenv("MYSQL_HOST")
    port = port or int(os.getenv("MYSQL_PORT", "3306"))
    user = user or os.getenv("MYSQL_USER")
    password = password or os.getenv("MYSQL_PASSWORD")
    database = database or os.getenv("MYSQL_DATABASE")

    missing = [name for name, value in [
        ("MYSQL_HOST", host),
        ("MYSQL_USER", user),
        ("MYSQL_PASSWORD", password),
        ("MYSQL_DATABASE", database),
    ] if not value]
    if missing:
        raise ValueError(
            "MySQL connection configuration is incomplete. "
            f"Missing: {', '.join(missing)}. "
            "Set them as arguments or environment variables."
        )

    return {
        "host": host,
        "port": port,
        "user": user,
        "password": password,
        "database": database,
    }


def connect_mysql(config: dict | None = None) -> mysql.connector.connection.MySQLConnection:
    """Create and return a MySQL connection."""
    config = config or get_mysql_config()
    return mysql.connector.connect(**config)


def fetch_query(query: str, params: tuple | None = None, config: dict | None = None) -> pd.DataFrame:
    """Execute a query and return the results as a DataFrame."""
    with connect_mysql(config) as connection:
        return pd.read_sql(query, connection, params=params)


def load_rides_table(table_name: str = "rides", config: dict | None = None) -> pd.DataFrame:
    """Load a rides table from MySQL into a pandas DataFrame."""
    query = f"SELECT * FROM `{table_name}`"
    return fetch_query(query, config=config)
