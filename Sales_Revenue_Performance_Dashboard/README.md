# Sales & Revenue Performance Dashboard

This package is a complete starter project for a Power BI Sales & Revenue Performance Dashboard.

## What is included
- Realistic star-schema CSV datasets
- Power BI theme JSON
- Recommended relationships
- DAX measure library
- Power Query setup notes
- Dashboard layout and KPI guide
- Executive summary PDF

## Suggested dashboard pages
1. Executive Overview
2. Revenue Trends
3. Product Performance
4. Customer & Region Analysis
5. Returns & Profitability

## Core KPIs
- Total Revenue: $8,184,386.43
- Total Profit: $3,091,178.43
- Profit Margin: 37.77%
- Average Order Value: $1,378.77
- Return Rate: 1.90%

## Files
- `data/` contains all source tables
- `powerbi/` contains theme, DAX, and model setup files
- `docs/` contains documentation and summary materials

## How to use
1. Import all CSVs from the `data/` folder into Power BI Desktop.
2. Create relationships using `powerbi/relationships.csv`.
3. Mark `dim_calendar` as the date table.
4. Add measures from `powerbi/recommended_dax_measures.txt`.
5. Apply `powerbi/sales_revenue_theme.json`.
6. Build visuals using `docs/dashboard_blueprint.md`.
