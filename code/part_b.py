import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")
import pandas as pd
from helpers import welch_test
from part_a import build_clean, write_results


def summary(df, key):
    g = df.groupby(key)
    table = pd.DataFrame({"orders": g["on_time"].count(),
                          "on_time_pct": g["on_time"].mean() * 100,
                          "mean_delivery_min": g["delivery_min"].mean()})
    return table.sort_values(by="on_time_pct", ascending=True)


def save(table, name, key):
    table.to_csv(f"outputs/{name}.csv", index_label=key, float_format="%.4f")


def main():
    df, _ = build_clean()
    df["cell"] = df["cluster"] + " | " + df["band"]
    cells = summary(df, "cell")
    cells = cells[cells["orders"] >= 150]
    bands, cats, clusters = (summary(df, k) for k in ("band", "category", "cluster"))
    save(cells, "part_b_cell_table", "cell")
    save(bands, "part_b_band_table", "band")
    save(cats, "part_b_category_table", "category")
    save(clusters, "part_b_cluster_table", "cluster")

    r = {"cells_with_150_or_more": len(cells)}
    for i in range(3):
        r[f"bottleneck_{i+1}"] = cells.index[i]
        r[f"bottleneck_{i+1}_on_time_pct"] = float(cells["on_time_pct"].iloc[i])
    r["fourth_lowest_cell"] = cells.index[3]
    r["fourth_lowest_on_time_pct"] = float(cells["on_time_pct"].iloc[3])
    for name, t in (("band", bands), ("category", cats), ("cluster", clusters)):
        r[f"lowest_{name}"] = t.index[0]
        r[f"lowest_{name}_on_time_pct"] = float(t["on_time_pct"].iloc[0])

    inside = df["cell"].isin(list(cells.index[:3]))
    r["bottleneck_orders"] = int(inside.sum())
    tests = [(df.loc[~inside, "delivery_min"], df.loc[inside, "delivery_min"]),
             (df.loc[df["cluster"] == "Thane", "delivery_min"], df.loc[df["cluster"] == "Powai", "delivery_min"])]
    for n, (a, b) in enumerate(tests, 1):
        mean_a, mean_b, t, dof, p = (float(v) for v in welch_test(a, b))
        r.update({f"test{n}_mean_a": mean_a, f"test{n}_mean_b": mean_b, f"test{n}_t": t,
                  f"test{n}_df": dof, f"test{n}_p_one_tail": p, f"test{n}_reject_h0": bool(p < 0.05)})
    write_results("outputs/part_b_results.txt", r)


if __name__ == "__main__":
    main()
