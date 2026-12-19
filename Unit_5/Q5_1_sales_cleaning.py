# Name: M.Sai Neeraj
# Roll Number: RU-25-10760
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import os

import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_FILE = os.path.join(BASE_DIR, "sales_raw.csv")
CLEAN_FILE = os.path.join(BASE_DIR, "sales_cleaned.csv")

pd.set_option("display.width", 130)
pd.set_option("display.max_columns", 20)
pd.set_option("display.float_format", lambda v: f"{v:,.2f}")


def build_raw_data():
    """18 transactions + 2 duplicate rows, with intentional NaN values."""
    nan = np.nan
    rows = [
        (1001, "2026-01-05", "North", "Electronics", "Laptop", 2, 55000),
        (1002, "2026-01-12", "South", "Furniture", "Office Chair", 5, 6500),
        (1003, "2026-01-18", "East", "Stationery", "Notebook Pack", 40, 250),
        (1004, "2026-02-02", "West", "Electronics", "Smartphone", 3, 22000),
        (1005, "2026-02-09", "North", "Furniture", "Desk", nan, 9000),          # missing units
        (1006, "2026-02-15", "South", "Electronics", "Headphones", 12, 2500),
        (1007, "2026-02-21", "East", "Stationery", "Pen Set", 60, 180),
        (1008, "2026-03-03", "West", "Furniture", "Bookshelf", 4, 4500),
        (1009, "2026-03-10", nan, "Electronics", "Monitor", 6, 12000),          # missing region
        (1010, "2026-03-17", "North", "Stationery", "Planner", 25, nan),        # missing price
        (1011, "2026-03-26", "South", "Electronics", "Laptop", 1, 55000),
        (1012, "2026-04-04", "East", "Furniture", "Office Chair", 8, 6500),
        (1013, "2026-04-11", "West", "Stationery", "Notebook Pack", nan, 250),  # missing units
        (1014, "2026-04-19", "North", "Electronics", "Smartphone", 5, 22000),
        (1015, "2026-04-27", nan, "Furniture", "Desk", 3, 9000),                # missing region
        (1016, "2026-05-06", "East", "Electronics", "Monitor", 4, 12000),
        (1017, "2026-05-14", "West", "Furniture", "Desk", 6, nan),              # missing price
        (1018, "2026-05-22", "North", "Stationery", "Pen Set", 35, 180),
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(rows, columns=columns)
    return pd.concat([df, df.iloc[[1, 6]]], ignore_index=True)  # add 2 duplicate rows


def main():
    df = build_raw_data()
    df.to_csv(RAW_FILE, index=False)
    print("=== RAW DATA ===")
    print(df)
    print(f"\nShape: {df.shape} | Duplicate rows: {df.duplicated().sum()}")
    print("\nMissing values per column:")
    print(df.isna().sum())

    # ---- Cleaning ----
    df = df.drop_duplicates().copy()
    df["Date"] = pd.to_datetime(df["Date"])
    for col in ("Units_Sold", "Unit_Price"):                 # numeric -> median
        df[col] = df[col].fillna(df[col].median())
    df["Units_Sold"] = df["Units_Sold"].round().astype(int)
    for col in ("Region", "Category", "Product"):             # categorical -> mode
        df[col] = df[col].fillna(df[col].mode()[0])
    print(f"\nAfter cleaning: shape {df.shape}, missing values left: {int(df.isna().sum().sum())}")

    # ---- Series arithmetic & data alignment ----
    bonus_units = pd.Series([2, 1, 5], index=[0, 3, 7])      # only some labels exist
    aligned = df["Units_Sold"].add(bonus_units, fill_value=0)
    print("\nData alignment demo (Units_Sold + bonus_units, matched by index label):")
    print(pd.DataFrame({"Units_Sold": df["Units_Sold"], "Bonus": bonus_units, "Aligned_Sum": aligned}).head(9))

    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
    df.to_csv(CLEAN_FILE, index=False)
    print("\n=== CLEANED DATA ===")
    print(df)

    # ---- loc / iloc filtering ----
    print("\nloc: North region orders with Total_Sales > 50,000")
    print(df.loc[(df["Region"] == "North") & (df["Total_Sales"] > 50000),
                 ["Order_ID", "Product", "Units_Sold", "Total_Sales"]])
    print("\nloc: Order_ID 1004 to 1008 (label slice)")
    print(df.loc[3:7, ["Order_ID", "Region", "Product", "Total_Sales"]])
    print("\niloc: first 5 rows, first 4 columns")
    print(df.iloc[:5, :4])

    # ---- Group summaries ----
    print("\nTotal_Sales by Region:")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nTotal_Sales by Category:")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

    print("\ndescribe():")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())
    print(f"\nSaved: {os.path.basename(RAW_FILE)}, {os.path.basename(CLEAN_FILE)}")


if __name__ == "__main__":
    main()
