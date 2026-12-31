import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")
from helpers import ols_report
from part_a import build_clean, write_results

FULL = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
FINAL = ["items", "distance_km", "evening_peak", "fruits_veg"]


def main():
    df, _ = build_clean()
    corr = df[FULL].corr()
    r = {"corr_riders_evening_peak": float(corr.loc["riders_per_open_order", "evening_peak"]),
         "corr_items_distance": float(corr.loc["items", "distance_km"])}

    full, full_r2, _ = ols_report(df[FULL], df["delivery_min"])
    r["full_model_r2"] = float(full_r2)
    r["full_model_coef_evening_peak"] = float(full.loc["evening_peak", "coef"])
    r["full_model_coef_riders"] = float(full.loc["riders_per_open_order", "coef"])

    table, r2, n = ols_report(df[FINAL], df["delivery_min"])
    table.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")
    r["model_n"] = int(n)
    r["model_r2"] = float(r2)
    for term in ["intercept"] + FINAL:
        r[f"coef_{term}"] = float(table.loc[term, "coef"])
        r[f"p_{term}"] = float(table.loc[term, "p_value"])

    fixes = {
        "evening_peak_capacity": r["coef_evening_peak"] * int(df["evening_peak"].sum()),
        "fruits_veg_picking": r["coef_fruits_veg"] * int(df["fruits_veg"].sum()),
        "shorter_radius_0_5km": r["coef_distance_km"] * 0.5 * n,
    }
    for i, (name, minutes) in enumerate(sorted(fixes.items(), key=lambda kv: -kv[1]), 1):
        r[f"fix_rank_{i}"] = name
        r[f"fix_rank_{i}_minutes_saved"] = float(minutes)

    def predict(row):
        return table.loc["intercept", "coef"] + sum(table.loc[c, "coef"] * row[c] for c in FINAL)

    df["residual"] = df["delivery_min"] - df.apply(predict, axis=1)
    res = df.groupby("cluster")["residual"].mean().sort_values(ascending=False)
    res.to_frame().to_csv("outputs/part_c_residual_by_cluster.csv", index_label="cluster", float_format="%.4f")
    flagged = sorted(res[res > 0.5].index)
    r["clusters_flagged_residual_gt_0_5"] = "; ".join(flagged) if flagged else "none"
    r["top_residual_cluster"] = res.index[0]
    r["top_residual_cluster_mean"] = float(res.iloc[0])
    write_results("outputs/part_c_results.txt", r)


if __name__ == "__main__":
    main()
