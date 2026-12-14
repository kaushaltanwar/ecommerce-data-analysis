# E-Commerce Data Analysis

Explore monthly sales, product categories and repeat purchasing in a Streamlit dashboard. Filter by month and category, inspect customer totals and export the filtered customer report as CSV.

## Sample findings

The synthetic store recorded 12 orders from January to April 2026. Excluding one cancellation and one full refund leaves ₹8,500 across 10 orders, averaging ₹850. Three of six paying customers purchased more than once. Customer A spent ₹2,800. April led with ₹2,800, twice March revenue.

Each row represents one single-category order. Revenue equals units times whole-rupee price for paid orders. The model excludes partial refunds, taxes, shipping and costs. Repeat buyers have at least two paid orders within the selected filters. Months without sales are omitted.

## Optional MySQL 8 setup

1. Create a dedicated empty database with `CREATE DATABASE shop_demo;` in MySQL. Use an account with CREATE, INSERT and SELECT on this demo database.
2. Copy .env.example to .env and enter the connection details. Keep credentials out of Git.
3. After installing dependencies, run `python sales.py` once. It creates demo_orders from schema.sql and inserts orders.csv using bound parameters. It refuses to replace an existing table.
4. Select MySQL in the sidebar. Compare the result with Sample CSV. Run insights.sql in the same database for monthly totals and repeat customers. A read-only account is sufficient after setup.

Tests exercise the CSV calculations and mock the database reader. The default dashboard requires no server.

## Run the demo

Use Python 3.12 from the repository root. On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python -m streamlit run app.py
```

## Development disclosure

OpenAI Codex generated the implementation, synthetic example, tests and documentation from a user-provided project brief and ran local tests. No production deployment or real customer results are claimed.

[Interview practice in Hinglish](INTERVIEW.md)

## Database verification

GitHub Actions starts a disposable MySQL 8.4 service. After the unit tests, check_mysql.py seeds the database, verifies that a second import cannot overwrite the table, compares every paid order against the CSV and executes both analytics queries. Run this check only with a fresh demo database.
