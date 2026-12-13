import pandas as pd

ID = 2026201202

df = pd.read_csv(f"orders_merged_{ID}.csv", parse_dates=["order_date"])
done = df[df["status"] == "completed"].copy()
done["month"] = done["order_date"].dt.month

# (a) şəhər x ay gəlir pivot cədvəli
pivot = done.pivot_table(index="city", columns="month", values="amount", aggfunc="sum").round(2)
print("===== (a) Şəhər x ay gəlir =====")
print(pivot.to_string())
pivot.to_csv("pivot_city_month.csv")

# (b) 1-ci və 2-ci sifariş arasındakı günlərin medianı
done = done.sort_values(["customer_id", "order_date", "order_id"])
done["n"] = done.groupby("customer_id").cumcount() + 1
first = done[done["n"] == 1].set_index("customer_id")["order_date"]
second = done[done["n"] == 2].set_index("customer_id")["order_date"]
gaps = (second - first).dropna().dt.days
print("\n===== (b) 1-ci və 2-ci sifariş arası =====")
print("2+ sifarişi olan müştəri sayı:", len(gaps))
print("median gün:", gaps.median())

# (c) ən çox gəlirli ay və şəhər
stacked = pivot.stack()
(best_city, best_month) = stacked.idxmax()
print("\n===== (c) Ən çox gəlir =====")
print("şəhər:", best_city, "| ay:", best_month, "| gəlir:", stacked.max())
print("ən gəlirli şəhər (cəmi):", done.groupby("city")["amount"].sum().idxmax())
print("ən gəlirli ay (cəmi):", done.groupby("month")["amount"].sum().idxmax())