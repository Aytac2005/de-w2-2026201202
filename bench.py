import time
import numpy as np
import pandas as pd
import polars as pl

ID = 2026201202

CITY_MAP = {
    "bakı": "Bakı", "baku": "Bakı", "baki": "Bakı",
    "gəncə": "Gəncə", "gence": "Gəncə", "ganja": "Gəncə",
    "sumqayıt": "Sumqayıt", "sumgait": "Sumqayıt",
    "lənkəran": "Lənkəran", "lankaran": "Lənkəran",
}


# ---------- pandas ----------
def pandas_pipeline():
    o = pd.read_csv(f"orders_{ID}.csv").drop_duplicates()
    c = pd.read_json(f"customers_{ID}.jsonl", lines=True).drop_duplicates()
    o["status"] = o["status"].str.strip().str.lower()
    c["city"] = c["city"].str.strip().str.lower().map(CITY_MAP)
    o["order_date"] = pd.to_datetime(o["order_date"], format="%d.%m.%Y")
    o = o[o["order_date"].dt.year <= 2026]
    o = o[o["amount"].notna()]
    o = o[o["amount"] >= 0]
    o = o[o["amount"] <= 1000]
    m = o.merge(c, on="customer_id", how="left", validate="m:1")
    m["city"] = m["city"].fillna("Naməlum")
    d = m[m["status"] == "completed"].copy()
    d["month"] = d["order_date"].dt.month
    pv = d.pivot_table(index="city", columns="month", values="amount", aggfunc="sum").round(2)
    return len(m), pv


# ---------- polars (lazy) ----------
def clean_lf():
    orders = (
        pl.scan_csv(f"orders_{ID}.csv", null_values=["N/A"])
        .unique(maintain_order=True)
        .with_columns(
            pl.col("status").str.strip_chars().str.to_lowercase(),
            pl.col("order_date").str.to_date("%d.%m.%Y"),
        )
        .filter(pl.col("order_date").dt.year() <= 2026)
        .filter(pl.col("amount").is_not_null())
        .filter(pl.col("amount") >= 0)
        .filter(pl.col("amount") <= 1000)
    )
    customers = (
        pl.scan_ndjson(f"customers_{ID}.jsonl")
        .unique(maintain_order=True)
        .with_columns(
            pl.col("city").str.strip_chars().str.to_lowercase().replace_strict(CITY_MAP)
        )
    )
    return orders.join(customers, on="customer_id", how="left", validate="m:1").with_columns(
        pl.col("city").fill_null("Naməlum")
    )


def agg_lf():
    return (
        clean_lf()
        .filter(pl.col("status") == "completed")
        .with_columns(pl.col("order_date").dt.month().alias("month"))
        .group_by("city", "month")
        .agg(pl.col("amount").sum().round(2))
    )


def polars_pipeline():
    return agg_lf().collect().pivot(
        on="month", index="city", values="amount", aggregate_function="sum"
    )


# ---------- nəticələrin eyniliyi ----------
n_pd, pv_pd = pandas_pipeline()
pv_pl = polars_pipeline()
n_pl = clean_lf().select(pl.len()).collect().item()

a = pv_pd.sort_index()
b = pv_pl.to_pandas().set_index("city").sort_index()
b = b[[str(i) for i in range(1, 13)]]
print("pandas təmiz sətir:", n_pd, "| polars təmiz sətir:", n_pl)
print("pivot eynidir:", np.allclose(a.values, b.values))

# ---------- vaxt ölçmələri (3 dəfə) ----------
def measure(fn):
    times = []
    for _ in range(3):
        t = time.perf_counter()
        fn()
        times.append(time.perf_counter() - t)
    return times

t_pd = measure(pandas_pipeline)
t_pl = measure(polars_pipeline)
print("\npandas  3 ölçmə (san):", [round(x, 3) for x in t_pd], "| orta:", round(sum(t_pd) / 3, 3))
print("polars  3 ölçmə (san):", [round(x, 3) for x in t_pl], "| orta:", round(sum(t_pl) / 3, 3))
print("sürət fərqi (pandas / polars):", round(sum(t_pd) / sum(t_pl), 2), "dəfə")

# ---------- explain ----------
plan = agg_lf().explain(optimized=True)
with open("polars_explain.txt", "w", encoding="utf-8") as f:
    f.write(plan)
print("\n===== explain(optimized=True) =====")
print(plan)