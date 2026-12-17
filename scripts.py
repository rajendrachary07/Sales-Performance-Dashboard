from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
source = ROOT / "data" / "sales_demo_dataset.csv"
df = pd.read_csv(source, parse_dates=["Order Date"])
required = {"Order ID","Order Date","Region","Category","Segment","Sales","Quantity","Discount","Profit"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")
if df["Order ID"].isna().any():
    raise ValueError("Order ID contains missing values")
if (df["Sales"] < 0).any() or (df["Quantity"] <= 0).any():
    raise ValueError("Invalid negative sales or non-positive quantity")
df = df.drop_duplicates().copy()
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month_name()
df["Year-Month"] = df["Order Date"].dt.to_period("M").astype(str)
df["Profit Margin"] = df["Profit"].div(df["Sales"].replace(0, pd.NA)).fillna(0)
out = ROOT / "data" / "sales_dashboard_data.csv"
df.to_csv(out, index=False, date_format="%Y-%m-%d")
print("Validation passed")
print("Rows:", len(df))
print("Sales:", round(df["Sales"].sum(), 2))
print("Profit:", round(df["Profit"].sum(), 2))
print("Orders:", df["Order ID"].nunique())
