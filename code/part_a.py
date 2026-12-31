import sys
sys.path.insert(0, ".")
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

CLUSTERS = {"andheri": "Andheri", "andheri w": "Andheri", "powai": "Powai", "thane": "Thane",
            "koramangala": "Koramangala", "kormangala": "Koramangala", "whitefield": "Whitefield",
            "white field": "Whitefield", "hsr": "HSR Layout", "hsr layout": "HSR Layout"}


def clean_cluster(text):
    return CLUSTERS[text.strip().lower()]


def clean_category(text):
    return text.strip().lower().replace("and", "&").title()


def band_of(hour):
    if hour <= 10:
        return "Morning"
    if hour <= 14:
        return "Lunch"
    if hour <= 18:
        return "Afternoon"
    return "Evening"


def build_clean():
    """Apply the pinned cleaning rules in order. Returns (clean table, results dict)."""
    raw = load_csv("data/orders_raw.csv")
    r = {"raw_rows": len(raw)}

    # 1. exact duplicates
    df = drop_exact_duplicates(raw).copy()
    r["duplicate_rows"] = len(raw) - len(df)
    r["rows_after_dedupe"] = len(df)

    # 2. count defects before changing anything
    bad_time = df["delivery_min"] > 90
    bad_dist = df["distance_km"] > 10
    r["blank_delivery_min"] = int(df["delivery_min"].isna().sum())
    r["impossible_delivery"] = int(bad_time.sum())
    r["impossible_distance"] = int(bad_dist.sum())
    r["distinct_cluster_spellings_before"] = count_distinct(df["cluster"])
    r["distinct_category_spellings_before"] = count_distinct(df["category"])

    # 3. standardise text
    df["cluster"] = df["cluster"].map(clean_cluster)
    df["category"] = df["category"].map(clean_category)
    r["distinct_cluster_after"] = count_distinct(df["cluster"])
    r["distinct_category_after"] = count_distinct(df["category"])

    # 4. impossible values -> median of valid values (medians computed first)
    med_time = float(df.loc[df["delivery_min"] <= 90, "delivery_min"].median())
    med_dist = float(df.loc[df["distance_km"] <= 10, "distance_km"].median())
    r["median_valid_delivery"] = med_time
    r["median_valid_distance"] = med_dist
    df.loc[bad_time, "delivery_min"] = med_time
    df.loc[bad_dist, "distance_km"] = med_dist

    # 5. blank delivery times
    df = df.dropna().copy()

    # 6. derived columns
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(lambda ts: int(ts[11:13]))
    df["band"] = df["order_hour"].map(band_of)
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)

    r["rows_clean"] = len(df)
    r["distinct_order_dates"] = count_distinct(df["order_date"])
    r["orders_mumbai"] = int((df["city"] == "Mumbai").sum())
    r["orders_bengaluru"] = int((df["city"] == "Bengaluru").sum())
    r["on_time_pct"] = float(df["on_time"].mean() * 100)
    r["on_time_pct_strict"] = float(df["on_time_strict"].mean() * 100)
    r["mean_delivery_min"] = float(df["delivery_min"].mean())
    r["median_delivery_min"] = float(df["delivery_min"].median())
    r["fruits_veg_orders"] = int(df["fruits_veg"].sum())
    r["evening_peak_orders"] = int(df["evening_peak"].sum())
    return df, r


def write_results(path, results):
    with open(path, "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")


if __name__ == "__main__":
    raw = load_csv("data/orders_raw.csv")
    with open("outputs/fingerprint.txt", "w") as f:
        f.write(f"orders_raw.csv rows = {len(raw)}\n")
        f.write(f"sum of items = {int(raw['items'].sum())}\n")
        f.write(f"sum of store_id = {int(raw['store_id'].sum())}\n")
    _, results = build_clean()
    write_results("outputs/part_a_results.txt", results)
