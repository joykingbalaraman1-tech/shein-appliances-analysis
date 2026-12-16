# SHEIN appliances analysis: business analyst guide

Last updated: 16 December 2026

## Purpose

This guide explains how the SHEIN appliances analysis was built, what every column and metric means, and how to read each chart, so an analyst can check, reuse or extend it.

The analysis covers 3,777 product listings from the Appliances section of SHEIN’s US site, captured once. It has four parts:

| Part | What it holds | Use it to |
| --- | --- | --- |
| Cleaned data (shein\_appliances\_clean.csv) | One row per product, blanks kept | Load into Power BI or other tools |
| Complete data (shein\_appliances\_complete.csv and the Claude Sheet) | Same rows, blanks filled and flagged | Browse every product with no gaps |
| Interactive dashboard | 5 headline numbers, 4 charts, top-10 table, 3 filters | Explore by price band, discount and best-seller status |
| Written report | Findings, 2 charts, recommendations | Share conclusions with non-analysts |

## Data dictionary

The cleaned dataset has 16 columns, one row per product; the complete file adds a 17th. “Blanks” counts empty cells in the cleaned file; the complete file fills them as shown.

| Column | Type | Meaning | Example | Blanks | Filled with (complete file) |
| --- | --- | --- | --- | --- | --- |
| Row ID | Whole number | Row number, 1 to 3,777 | 1 | 0 |  |
| Product Name | Text | Listing title, spaces tidied | 1pc Portable Hanging Neck Fan | 0 |  |
| Product URL | Text | Listing link, tracking removed | https://us.shein.com/… | 3,737 | “Not available” |
| Price (USD) | Decimal | Selling price | 6.48 | 0 |  |
| Discount % | Decimal, 0–1 | Discount off the original price; 0.20 = 20% | 0.20 | 0 |  |
| Has Discount | Yes/No | Whether the product shows a discount | Yes | 0 |  |
| Original Price (USD) | Decimal | Price before discount, worked back | 8.10 | 0 |  |
| Discount Amount (USD) | Decimal | Original price minus price | 1.62 | 0 |  |
| Best Seller Rank | Whole number, 1–10 | Place in its category’s best-seller list | 4 | 3,218 | 0 (not ranked) |
| Is Best Seller | Yes/No | Whether it has a rank | Yes | 0 |  |
| Top Rated | Yes/No | Ranked in a “Top rated” list | Yes | 0 |  |
| Best Seller Category | Text | Category it is ranked in | Portable Fans | 3,218 | “Not a best seller” |
| Sold Recently (min) | Whole number | Units sold, lower bound; “1.2k+” = 1,200 | 400 | 2,425 | 330 (the average) |
| Sales Label | Text | Original sales label, shortened | 400+ | 2,425 | “Average estimate” |
| Price Band | Text | Price group: Under $5, $5–10, $10–25, $25–50, $50–100, $100+ | $5–10 | 0 |  |
| Price Band Order | Whole number, 1–6 | Sort order for Price Band | 2 | 0 |  |
| Sold Recently Is Estimate | Yes/No | Complete file only: Yes where 330 was filled in | No |  |  |

## Data preparation

The raw export (3,986 rows, 8 columns with web-page names) went through these steps, in order:

1. **Remove duplicates:** 209 rows identical in every column were dropped, leaving 3,777.
2. **Merge names:** the product name sat in one of two columns; the filled one was kept and extra spaces removed.
3. **Clean links:** tracking text after “?” was cut from the 40 links that exist.
4. **Prices to numbers:** “$1,430.99” became 1430.99.
5. **Discounts to numbers:** “-22%” became 0.22; no discount became 0, with Has Discount = No.
6. **Original price:** worked back as price ÷ (1 − discount), rounded to cents. The discount is a whole percentage, so this can be a few cents off.
7. **Ranks:** “#4 Best Sellers” became rank 4; “in Top rated in Portable Fans” became category Portable Fans with Top Rated = Yes.
8. **Sales to numbers:** “5.6k+ sold recently” became 5,600; “10+” became 10. These are lower bounds.
9. **Price bands:** each price was put in one of six bands, lower edge included (a $5.00 item is in $5–10).
10. **Complete file only:** blanks were filled as the data dictionary shows, and estimated sales flagged.

The same steps can be rerun on a new export (see Updating the analysis).

## Metric definitions

Every headline number on the dashboard and in the report comes from one of these definitions. On the dashboard each one recalculates for the products the filters select.

| Metric | Calculation | Value (all products) | Note |
| --- | --- | --- | --- |
| Products | Count of rows | 3,777 |  |
| Average price | Mean of Price (USD) | $41.17 | Skewed by a few items over $1,000; the median is $16.10 |
| Average discount | Mean of Discount %, full-price items counted as 0% | 17% | Among discounted items only: 29% |
| On discount | Count where Has Discount = Yes | 2,259 (60%) |  |
| Best sellers | Count where Is Best Seller = Yes | 559 |  |
| Units sold (real) | Sum of Sold Recently (min) where Sold Recently Is Estimate = No | 445,650 | Lower bound; 1,352 products |
| Share of products | Products in a band ÷ all products | Under $5: 21% |  |
| Share of units sold | Real units in a band ÷ all real units | Under $5: 55% |  |

**Rule for every sales number:** only real sales figures are counted. The 330 filled into 2,425 blank rows is never summed, because it would add 800,250 made-up units, more than all the real ones.

## Chart guide

Seven charts tell the story. Charts 1–5 are on the dashboard (1–3 also appear on the Claude Sheet’s Dashboard tab); 6 and 7 are in the report. Values below are for all products, with no filters.

### 1. Products by price band (dashboard)

- **Shows:** how many products sit in each of the six price bands.
- **How to read:** taller bar = more listings at that price. Bands run cheapest to dearest, left to right.
- **Calculation:** count of products per Price Band, after the Discount and Best seller filters. The Price band filter does not hide bars; it greys out the other bands instead.
- **Finding:** $10–25 is the largest band (996 products); 63% of products cost under $25.
- **Watch out:** this is supply (what is listed), not demand (what sells). Compare with chart 3.

### 2. Average discount by price band (dashboard)

- **Shows:** the average discount in each band.
- **How to read:** taller bar = bigger typical discount in that band.
- **Calculation:** mean of Discount % per band, with full-price products counted as 0%.
- **Finding:** discounts rise with price, from 13% under $5 (9% for $5–10) to 26% over $100.
- **Watch out:** an average over all products mixes how many are discounted with how deep the cut is. Chart 6 separates the two.

### 3. Units sold by price band (dashboard)

- **Shows:** recorded units sold in each band.
- **How to read:** taller bar = more sales volume. Labels over 10,000 are shortened (246k).
- **Calculation:** sum of Sold Recently (min) per band, real figures only.
- **Finding:** Under $5 sold 246,070 units, $100+ only 490: volume falls sharply as price rises.
- **Watch out:** bands have different numbers of products, and only 36% of products have a sales figure. Chart 7 adjusts for band size.

### 4. Top best-seller categories (dashboard)

- **Shows:** the 10 categories with the most best-selling products.
- **How to read:** longer bar = more of that category’s products made a top-10 best-seller list.
- **Calculation:** count of products with Is Best Seller = Yes, grouped by Best Seller Category, top 10 kept; ties sorted A–Z.
- **Finding:** hair and beauty tools lead: hair dryers (14), laser hair removal (12), LED makeup mirrors (10).
- **Watch out:** each category’s list holds at most 10 products, so these counts are small and close together. Treat the order as rough.

### 5. Top 10 products by units sold (dashboard table)

- **Shows:** the 10 products with the highest real sales figure.
- **How to read:** rank 1 sold the most; price and discount sit beside each.
- **Calculation:** products with a real sales figure, sorted by Sold Recently (min) high to low, cheaper first on ties.
- **Finding:** all 10 cost under $12, and 6 are small handheld fans.
- **Watch out:** sales labels cap in steps (10k+), so the top two tie at 10,000.

### 6. Discount depth and share on sale (report)

- **Shows:** the average discount per band, with the share of products on sale written under each bar.
- **How to read:** bar height = average discount; darker shades = pricier bands; the line under each bar = how many products in that band are discounted.
- **Calculation:** as chart 2, plus count of Has Discount = Yes ÷ products, per band.
- **Finding:** 91% of $100+ items are on sale, against under half of items under $10. Pricier items are both more often and more deeply discounted.

### 7. Share of products vs share of units sold (report)

- **Shows:** for each band, its share of all products (grey) beside its share of all real units sold (blue).
- **How to read:** where blue is taller than grey, that band sells more than its size suggests; where grey is taller, it sells less.
- **Calculation:** products in band ÷ 3,777, and real units in band ÷ 445,650.
- **Finding:** items under $10 are 37% of products but 80% of units; items over $50 are 20% of products but under 1% of units.
- **Watch out:** this is the fairest single view of demand by price, but it still uses only the products that show sales.

## Using the dashboard

Three filters and a click on any price-band bar change every number on the page at once.

| Control | Options | What it changes |
| --- | --- | --- |
| Price band | All, or one of six bands | Headline numbers, categories, top-10 table; band charts grey out the other bands |
| Discount | All, On discount, Full price | Everything |
| Best seller | All, Best sellers only, Not best sellers | Everything |
| Click a price-band bar | Any of charts 1–3 | Sets the Price band filter; click the same bar again to clear it |
| Reset filters |  | Returns every filter to All |

Useful questions to try:

- **Do discounts help cheap items sell?** Set Price band to Under $5, then switch Discount between On discount and Full price, and compare Units sold.
- **What makes a best seller?** Set Best seller to Best sellers only and compare average price and discount with Not best sellers.
- **Which categories win at high prices?** Click the $50–100 bar and read the categories chart.

Hover over any bar to see its exact value. Open Sources (beside the page) to see how each number is calculated or download the data.

## Caveats for analysts

- **Survivorship in sales data:** only 36% of products show a sales figure. SHEIN likely shows labels only above a threshold (the smallest is 10+), so missing products probably sold less. Sales totals describe sellers, not the whole range.
- **Never sum the filled 330:** in the complete file, filter Sold Recently Is Estimate = No before any sales sum or average.
- **Lower bounds:** “100+” is stored as 100. True volumes are higher, and “recently” has no stated time window.
- **Rank 0 is not a rank:** in the complete file, filter Is Best Seller = Yes before averaging Best Seller Rank.
- **Mean vs median price:** the price spread is very skewed ($0.50 to $2,399.99). Use the median for a typical product.
- **Correlation only:** discounted products sell less per listing, but SHEIN may discount slow sellers. Do not read this as “discounts reduce sales”.
- **One snapshot:** no dates, so no trends or seasonality. The fan results may reflect the season the data was captured in.
- **Keyword groups:** groups such as “fans” match words in product names and can miscount a few products.

## Updating the analysis

A new SHEIN export goes through the same pipeline, and every chart and number recalculates from it.

1. Export the listings with the same 8 columns as the original file and save it as `data/shein_appliances_raw.csv`.
2. Run `python scripts/clean_data.py` to rebuild the clean and complete files.
3. Run `python scripts/make_charts.py` to redraw the charts in `images/`.
4. Reload the clean file in Power BI or the dashboard, and update the figures in `reports/report.md`.
5. Keep a dated copy of each export, so later runs can compare periods and show trends.
