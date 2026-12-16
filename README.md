# SHEIN Appliances: Pricing, Discount and Sales Analysis

An end-to-end data analysis of **3,986 product listings** from the Appliances section of SHEIN's US website: from a messy web-scraped export to a clean dataset, an interactive dashboard, a written report and an analyst guide.

**Key finding:** cheap items drive almost all sales. Products under $10 are **37% of listings but 80% of recorded units sold**, while expensive items are discounted the most yet barely sell.

![Share of products vs share of units sold](images/03_products_vs_units.svg)

---

## Key insights

| # | Insight | Evidence |
|---|---|---|
| 1 | **Low prices drive volume** | Items under $5 bring 55% of recorded units; items over $50 bring under 1% |
| 2 | **Discounts grow with price** | Average discount rises from 13% (under $5) to 26% (over $100); 91% of $100+ items are on sale |
| 3 | **Discounts don't mean more sales** | Discounted products sold a median of 60 units vs 100 for full-price products |
| 4 | **Fans are the star product** | 6 of the top 10 sellers are handheld fans; "fan" listings are 18% of products but 52% of units |
| 5 | **Best sellers are cheap** | Median price $9.01 for best sellers vs $17.99 for the rest |
| 6 | **Hair and beauty lead the categories** | Hair dryers (14), laser hair removal (12) and LED makeup mirrors (10) top the best-seller list |

![Average discount by price band](images/02_discount_by_band.svg)

![Top best-seller categories](images/04_top_categories.svg)

---

## Project workflow

1. **Data cleaning (Python, pandas)**: removed 209 duplicate rows, merged split name columns, and converted prices (`"$1,430.99"`), discounts (`"-22%"`) and sales labels (`"5.6k+ sold recently"`) into numbers.
2. **Feature engineering**: original price, discount amount, price bands, best-seller rank and category, and a Top Rated flag.
3. **Missing data handling**: a clean version with blanks kept for analysis, and a complete version with blanks filled (sales filled with the average and **flagged**, so estimates are never counted as real sales).
4. **Visualisation**: an interactive dashboard with filters and click-to-filter charts, a spreadsheet dashboard, and static charts in Python (matplotlib).
5. **Reporting**: a written report with insights and recommendations, plus a business analyst guide with a data dictionary, metric definitions and an explanation of every chart.

## Repository structure

```
shein-appliances-analysis/
├── data/
│   ├── shein_appliances_raw.csv        # original scraped export (3,986 rows)
│   ├── shein_appliances_clean.csv      # cleaned, blanks kept (3,777 rows) – use for analysis / Power BI
│   └── shein_appliances_complete.csv   # cleaned, blanks filled and flagged
├── scripts/
│   ├── clean_data.py                   # raw -> clean + complete
│   └── make_charts.py                  # draws the charts in images/
├── images/                             # charts used in this README and the report
├── reports/
│   ├── report.md                       # findings, insights and recommendations
│   └── analyst_guide.md                # data dictionary, metrics, chart-by-chart guide
└── requirements.txt
```

## How to run

```bash
pip install -r requirements.txt
python scripts/clean_data.py    # rebuilds both cleaned files from the raw export
python scripts/make_charts.py   # redraws the charts in images/
```

## Tools and skills

**Python** (pandas, NumPy, matplotlib) · **data cleaning and feature engineering** · **missing-data strategy** · **dashboard design** (interactive filters, KPIs) · **Power BI-ready data modelling** · **business reporting and storytelling**

## Data notes and limitations

- One snapshot of listings, so no trends over time.
- Only 36% of products show a sales figure; all sales numbers use real figures only, and they are lower bounds ("100+" counts as 100).
- Correlation, not cause: SHEIN may discount slow sellers, so lower sales for discounted items do not prove discounts hurt sales.

See [`reports/analyst_guide.md`](reports/analyst_guide.md) for full definitions and [`reports/report.md`](reports/report.md) for the complete findings.
