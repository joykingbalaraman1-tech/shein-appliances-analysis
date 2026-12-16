"""Draw the README / report charts from the cleaned data.

Usage:
    python scripts/make_charts.py
Writes SVG files to images/.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "images"
IMG.mkdir(exist_ok=True)
df = pd.read_csv(ROOT / "data" / "shein_appliances_clean.csv")
real = df[df["Sold Recently (min)"].notna()]  # real sales figures only

BLUE, GREY, TEXT, MUTED = "#2774d9", "#c4c4bc", "#1f1f1f", "#6b6b6b"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.spines.left": False,
                     "svg.fonttype": "none", "svg.hashsalt": "shein"})


def finish(ax, title, subtitle, path):
    ax.set_title(title, loc="left", fontsize=14, color=TEXT, pad=26)
    ax.text(0, 1.02, subtitle, transform=ax.transAxes, fontsize=9.5, color=MUTED)
    ax.set_yticks([])
    ax.tick_params(axis="x", length=0, colors=MUTED)
    ax.figure.tight_layout()
    ax.figure.savefig(IMG / path)
    plt.close(ax.figure)


bands = df.groupby("Price Band Order").agg(
    band=("Price Band", "first"), products=("Row ID", "size"), disc=("Discount %", "mean"),
    on_sale=("Has Discount", lambda s: (s == "Yes").mean()))
units = real.groupby("Price Band Order")["Sold Recently (min)"].sum()
bands["units"] = units.reindex(bands.index).fillna(0)

# 1. Products by price band
fig, ax = plt.subplots(figsize=(8, 4.2))
b = ax.bar(bands.band, bands.products, color=BLUE, width=0.5)
ax.bar_label(b, labels=[f"{v:,}" for v in bands.products], padding=3, color=TEXT)
top = bands.loc[bands.products.idxmax()]
finish(ax, f"{top.band} has the most products ({top.products:,})",
       f"Number of products in each price band · {len(df):,} products", "01_products_by_band.svg")

# 2. Average discount by price band
fig, ax = plt.subplots(figsize=(8, 4.2))
alphas = [0.35 + 0.65 * i / (len(bands) - 1) for i in range(len(bands))]
b = ax.bar(bands.band, bands.disc * 100, color=[(*matplotlib.colors.to_rgb(BLUE), a) for a in alphas], width=0.5)
ax.bar_label(b, labels=[f"{v:.0%}" for v in bands.disc], padding=3, color=TEXT)
ax.set_xticks(range(len(bands)))
ax.set_xticklabels([f"{r.band}\n{r.on_sale:.0%} on sale" for r in bands.itertuples()])
finish(ax, "Pricier items get about twice the discount of the cheapest",
       "Average discount by price band (full-price items count as 0%)", "02_discount_by_band.svg")

# 3. Share of products vs share of units sold
fig, ax = plt.subplots(figsize=(8, 4.4))
x = range(len(bands))
ps = bands.products / bands.products.sum() * 100
us = bands.units / bands.units.sum() * 100
fmt = lambda v: "<1%" if v < 1 else f"{v:.0f}%"
b1 = ax.bar([i - 0.18 for i in x], ps, width=0.34, color=GREY, label="Share of products")
b2 = ax.bar([i + 0.18 for i in x], us, width=0.34, color=BLUE, label="Share of units sold")
ax.bar_label(b1, labels=[fmt(v) for v in ps], padding=3, color=MUTED, fontsize=9)
ax.bar_label(b2, labels=[fmt(v) for v in us], padding=3, color=TEXT, fontsize=9)
ax.set_xticks(list(x)); ax.set_xticklabels(bands.band)
ax.legend(frameon=False, loc="upper right")
finish(ax, "Items under $10 are a third of products but most of the sales",
       f"Share of {len(df):,} products and of {int(bands.units.sum()):,} recorded units sold",
       "03_products_vs_units.svg")

# 4. Top best-seller categories
cats = (df[df["Is Best Seller"] == "Yes"]["Best Seller Category"].value_counts()
        .rename_axis("category").reset_index(name="n")
        .sort_values(["n", "category"], ascending=[False, True]).head(10).iloc[::-1])
fig, ax = plt.subplots(figsize=(8, 4.6))
b = ax.barh(cats.category, cats.n, color=BLUE, height=0.55)
ax.bar_label(b, padding=3, color=TEXT)
ax.set_xticks([]); ax.tick_params(axis="y", length=0, colors=TEXT)
ax.spines["bottom"].set_visible(False)
ax.set_title("Hair and beauty tools lead the best-seller categories", loc="left", fontsize=14, color=TEXT, pad=26)
ax.text(0, 1.02, "Number of best-selling products per category, top 10", transform=ax.transAxes, fontsize=9.5, color=MUTED)
fig.tight_layout(); fig.savefig(IMG / "04_top_categories.svg"); plt.close(fig)

print("charts written to", IMG)
