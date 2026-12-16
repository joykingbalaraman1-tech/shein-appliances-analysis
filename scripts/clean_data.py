"""Clean the raw SHEIN appliances export.

Usage:
    python scripts/clean_data.py

Reads  data/shein_appliances_raw.csv
Writes data/shein_appliances_clean.csv     (blanks kept, for analysis / Power BI)
       data/shein_appliances_complete.csv  (blanks filled and flagged)
"""
import re
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
RAW = DATA / "shein_appliances_raw.csv"
CLEAN = DATA / "shein_appliances_clean.csv"
COMPLETE = DATA / "shein_appliances_complete.csv"

BINS = [0, 5, 10, 25, 50, 100, np.inf]
LABELS = ["Under $5", "$5–10", "$10–25", "$25–50", "$50–100", "$100+"]


def parse_sold(label):
    """'5.6k+ sold recently' -> 5600, '10+ sold recently' -> 10 (lower bounds)."""
    if not isinstance(label, str):
        return np.nan
    m = re.match(r"([\d.]+)(k?)\+", label)
    if not m:
        return np.nan
    return int(round(float(m.group(1)) * (1000 if m.group(2) else 1)))


def clean(raw: pd.DataFrame) -> pd.DataFrame:
    df = raw.drop_duplicates()  # 1. remove exact duplicate rows
    out = pd.DataFrame()

    # 2. product name sits in one of two columns
    out["Product Name"] = (
        df["goods-title-link--jump"].fillna(df["goods-title-link"])
        .str.strip().str.replace(r"\s+", " ", regex=True)
    )
    # 3. link without tracking parameters
    out["Product URL"] = df["goods-title-link--jump href"].str.split("?").str[0]
    # 4. "$1,430.99" -> 1430.99
    out["Price (USD)"] = df["price"].str.replace(r"[$,]", "", regex=True).astype(float)
    # 5. "-22%" -> 0.22
    disc = df["discount"].str.extract(r"(\d+)")[0].astype(float) / 100
    out["Discount %"] = disc.fillna(0)
    out["Has Discount"] = np.where(disc.notna(), "Yes", "No")
    # 6. original price worked back from the discount
    out["Original Price (USD)"] = (out["Price (USD)"] / (1 - out["Discount %"])).round(2)
    out["Discount Amount (USD)"] = (out["Original Price (USD)"] - out["Price (USD)"]).round(2)
    # 7. best-seller rank and category
    out["Best Seller Rank"] = df["rank-title"].str.extract(r"#(\d+)")[0].astype("Int64")
    out["Is Best Seller"] = np.where(out["Best Seller Rank"].notna(), "Yes", "No")
    sub = df["rank-sub"].str.strip()
    out["Top Rated"] = np.where(sub.str.contains("Top rated", na=False), "Yes", "No")
    out["Best Seller Category"] = (
        sub.str.replace(r"^in\s+", "", regex=True).str.replace(r"^Top rated in\s+", "", regex=True)
    )
    # 8. sales labels to numbers
    out["Sold Recently (min)"] = df["selling_proposition"].map(parse_sold).astype("Int64")
    out["Sales Label"] = df["selling_proposition"].str.replace(" sold recently", "", regex=False)
    # 9. price bands (lower edge included)
    out["Price Band"] = pd.cut(out["Price (USD)"], BINS, labels=LABELS, right=False).astype(str)
    out["Price Band Order"] = pd.cut(out["Price (USD)"], BINS, labels=range(1, 7), right=False).astype(int)

    out.insert(0, "Row ID", range(1, len(out) + 1))
    return out


def fill(clean_df: pd.DataFrame) -> pd.DataFrame:
    """10. Complete version: no blanks; estimated sales are flagged."""
    o = clean_df.copy()
    avg = round(o["Sold Recently (min)"].mean())
    o["Sold Recently Is Estimate"] = np.where(o["Sold Recently (min)"].isna(), "Yes", "No")
    o["Sold Recently (min)"] = o["Sold Recently (min)"].fillna(avg).astype(int)
    o["Sales Label"] = o["Sales Label"].fillna("Average estimate")
    o["Best Seller Rank"] = o["Best Seller Rank"].fillna(0).astype(int)
    o["Best Seller Category"] = o["Best Seller Category"].fillna("Not a best seller")
    o["Product URL"] = o["Product URL"].fillna("Not available")
    return o


if __name__ == "__main__":
    raw = pd.read_csv(RAW)
    c = clean(raw)
    c.to_csv(CLEAN, index=False, encoding="utf-8-sig")
    fill(c).to_csv(COMPLETE, index=False, encoding="utf-8")
    print(f"{len(raw)} raw rows -> {len(c)} clean rows")
