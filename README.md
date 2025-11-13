# Utility Data Hub (Demo)

A small, realistic data integration and reporting demo inspired by the
day-to-day work of a Data Systems Analyst at a municipal utility
(e.g., wastewater / sewer district).

## What it does

- Simulates multiple line-of-business systems via CSV exports:
  - `WorkOrders` (maintenance tickets)
  - `ScadaAlarms` (SCADA pump station alarms)
- Integrates them into a central SQL database (`ncsd.db` using SQLite).
- Generates example reports:
  - `reports/overdue_high_priority_work_orders.csv`
  - `reports/assets_with_repeated_alarms.csv`

The same patterns can be applied to MS SQL Server, SSRS, Power BI, or
Google Workspace / Microsoft 365 integrations.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python main.py init-db
python main.py load-data
python main.py run-reports

