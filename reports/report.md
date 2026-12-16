# SHEIN Appliances Report

## Summary

Cheap items drive almost all of SHEIN's appliance sales: products under $10 are 37% of listings but 80% of recorded units sold.

- **Price:** the typical product costs $16.10 (median); the average is pulled up to $41.17 by a few items over $1,000.
- **Discounts grow with price:** the average discount rises from 13% for items under $5 to 26% for items over $100, and 91% of $100+ items are discounted.
- **Discounts don't mean more sales:** discounted products sold a median of 60 units, against 100 for full-price products.
- **Fans lead:** listings with "fan" in the name are 18% of products but 52% of recorded units sold.
- **Best sellers are cheap:** their median price is $9.01, half the $17.99 of other products.
- **Hair and beauty tools** fill most of the top best-seller categories.

## About the data

The data is 3,986 product listings from the Appliances section of SHEIN's US site, cut to 3,777 after removing 209 exact duplicate rows.

- **Cleaning:** prices, discounts and "5.6k+ sold recently" labels were turned into numbers; product names from two columns were merged; best-seller ranks were split into a rank (1–10) and a category.
- **Sales figures:** only 1,352 products (36%) show a "sold recently" figure. **This report uses only the real figures** for every sales number.
- **Units sold** are lower bounds: "100+ sold" counts as 100.
- **Product groups** such as "fans" come from keywords in the product name, so they are approximate.

## Pricing

Most products are cheap: 63% cost under $25, and the busiest band is $10–25 with 996 products.

| Price band | Products | Share of products | Best sellers |
| --- | --- | --- | --- |
| Under $5 | 786 | 21% | 187 |
| $5–10 | 597 | 16% | 110 |
| $10–25 | 996 | 26% | 149 |
| $25–50 | 648 | 17% | 62 |
| $50–100 | 411 | 11% | 26 |
| $100+ | 339 | 9% | 25 |

Prices range from $0.50 to $2,399.99. The median of $16.10 is a better guide to a typical product than the $41.17 average.

![Products by price band](../images/01_products_by_band.svg)

## Discounts

The more an item costs, the more likely it is discounted and the deeper the cut: 91% of items over $100 are on sale.

![Average discount by price band](../images/02_discount_by_band.svg)

60% of all products are discounted, by 29% on average when they are. 395 products are 50% off or more.

## Sales

Sales are heavily skewed to the cheapest items: under $5 alone brings 55% of recorded units, while items over $50 bring less than 1%.

![Share of products vs share of units sold](../images/03_products_vs_units.svg)

Full-price products sold a median of 100 units each against 60 for discounted ones, so discounts do not appear to drive volume.

## Best sellers and categories

The 559 best sellers (ranked in a category's top 10) are cheaper and less discounted than other products: a median price of $9.01 against $17.99, and an average discount of 13% against 18%. They are spread across 123 categories; hair and beauty tools take 6 of the top 10.

![Top best-seller categories](../images/04_top_categories.svg)

## Top products

The 10 best-selling products all cost under $12, and 6 of them are small handheld fans.

| Product | Price (USD) | Discount | Units sold |
| --- | --- | --- | --- |
| Electric nose hair trimmer | 2.07 | 10% | 10,000+ |
| USB charging hair trimmer | 1.74 | 52% | 10,000+ |
| Lipstick-style face hair epilator | 2.60 | 4% | 8,700+ |
| Cordless heating pad, 1800mAh | 11.40 | none | 7,800+ |
| Cat-ear mini handheld fan with LED | 4.20 | none | 7,700+ |
| Rechargeable mini handheld fan N15 | 8.10 | none | 7,000+ |
| Ultra-quiet USB mini handheld fan | 4.60 | none | 6,900+ |
| Handheld LED light and mini fan | 4.10 | none | 6,300+ |
| Mini handheld fan (AA batteries) | 2.90 | 6% | 5,800+ |
| Mini handheld fan with lanyard | 0.88 | 72% | 5,600+ |

## Insights and recommendations

1. **Lead with items under $10.** They bring 80% of recorded sales from 37% of listings.
2. **Big discounts on expensive items are not working.** Items over $100 are almost all discounted, by 26% on average, yet sold only 490 recorded units in total.
3. **Full price is not a barrier for cheap items.** Full-price products sold more per listing (median 100 units) than discounted ones (60).
4. **Fans are the standout product.** Handheld and neck fans make up 6 of the top 10 sellers and about half of recorded units. Seasonal demand may explain part of this.
5. **Hair and beauty is the strongest category group** among best sellers.
6. **Fill the sales gap before big decisions.** With 64% of products missing a sales figure, fuller sales data would make every finding more reliable.

## Limits of the data

- **One snapshot:** no trends over time.
- **Missing sales:** only 36% of products show a sales figure; products without one may sell less.
- **Lower bounds:** "sold recently" labels round down, with no stated time window.
- **Correlation, not cause:** SHEIN may discount slow sellers.
- **Keyword groups:** "fans" and other groups are matched on product names.
