import argparse
import os
import sqlite3
from datetime import datetime, timedelta

import pandas as pd

DB_PATH = "ncsd.db"


def get_conn():
    return sqlite3.connect(DB_PATH)


def init_db():
    """Initialize the SQLite database using the schema SQL file."""
    schema_path = os.path.join("sql", "schema_sqlite.sql")
    if not os.path.exists(schema_path):
        raise FileNotFoundError(f"Schema file not found at {schema_path}")

    with get_conn() as conn, open(schema_path, "r") as f:
        conn.executescript(f.read())

    print(f"Initialized database at {DB_PATH}")


def load_data():
    """Load CSVs from data/ into the database."""
    with get_conn() as conn:
        work_orders_df = pd.read_csv("data/work_orders.csv")
        scada_df = pd.read_csv("data/scada_alarms.csv")

        work_orders_df.to_sql("WorkOrders", conn, if_exists="append", index=False)
        scada_df.to_sql("ScadaAlarms", conn, if_exists="append", index=False)

    print("Loaded data into WorkOrders and ScadaAlarms tables.")


def run_reports():
    """Run a couple of example reports and write them to reports/."""
    os.makedirs("reports", exist_ok=True)
    # Fixed "today" for reproducible demo; you can switch to datetime.today()
    today = datetime(2025, 10, 10)
    cutoff = today - timedelta(days=7)

    with get_conn() as conn:
        # 1) Overdue high-priority work orders (open > 7 days)
        query_overdue = """
            SELECT
                id,
                asset_id,
                opened_date,
                status,
                district,
                description
            FROM WorkOrders
            WHERE status = 'Open'
              AND priority = 'High'
              AND date(opened_date) <= date(?)
            ORDER BY district, opened_date;
        """
        overdue_df = pd.read_sql_query(
            query_overdue,
            conn,
            params=[cutoff.strftime("%Y-%m-%d")],
        )
        overdue_path = os.path.join("reports", "overdue_high_priority_work_orders.csv")
        overdue_df.to_csv(overdue_path, index=False)
        print(f"Generated report: {overdue_path}")

        # 2) Assets with >1 alarm (potential problem assets)
        query_hot_assets = """
            SELECT
                asset_id,
                COUNT(*) AS alarm_count
            FROM ScadaAlarms
            GROUP BY asset_id
            HAVING COUNT(*) > 1
            ORDER BY alarm_count DESC;
        """
        hot_assets_df = pd.read_sql_query(query_hot_assets, conn)
        hot_assets_path = os.path.join("reports", "assets_with_repeated_alarms.csv")
        hot_assets_df.to_csv(hot_assets_path, index=False)
        print(f"Generated report: {hot_assets_path}")

    print("All reports generated.")


def main():
    parser = argparse.ArgumentParser(
        description="Utility Data Hub - integration & reporting demo"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("init-db", help="Create/replace the database schema")
    subparsers.add_parser("load-data", help="Load sample CSV data into the database")
    subparsers.add_parser("run-reports", help="Run example reporting queries")

    args = parser.parse_args()

    if args.command == "init-db":
        init_db()
    elif args.command == "load-data":
        load_data()
    elif args.command == "run-reports":
        run_reports()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

