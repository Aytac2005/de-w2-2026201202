import csv
import os
import pandas as pd

ID = 2026201202
LOG = "cleaning_log.csv"

# Hər işləyəndə jurnalı sıfırdan yaradırıq
if os.path.exists(LOG):
    os.remove(LOG)
with open(LOG, "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerow(["addım", "əvvəl_sətir", "sonra_sətir", "təsir_edən_sətir", "səbəb"])


def log(step, before, after, affected, reason):
    with open(LOG, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([step, before, after, affected, reason])


orders = pd.read_csv(f"orders_{ID}.csv")
customers = pd.read_json(f"customers_{ID}.jsonl", lines=True)

# ===== ADDIM 1: dublikatlar =====
b = len(orders)
orders = orders.drop_duplicates()
log("orders dublikat", b, len(orders), b - len(orders), "Tam eyni sətirlər (unikallıq)")

b = len(customers)
customers = customers.drop_duplicates()
log("customers dublikat", b, len(customers), b - len(customers), "Tam eyni sətirlər (unikallıq)")

# ===== YENİ ADDIMLAR BURADAN AŞAĞI ƏLAVƏ OLUNACAQ =====
# ===== ADDIM 2: status normallaşdırma =====
before_vals = orders["status"].copy()
orders["status"] = orders["status"].str.strip().str.lower()
changed = (before_vals != orders["status"]).sum()
log("status kiçik hərf", len(orders), len(orders), changed, "Completed/completed eyni dəyərdir (ardıcıllıq)")

# ===== ADDIM 3: city normallaşdırma =====
CITY_MAP = {
    "bakı": "Bakı", "baku": "Bakı", "baki": "Bakı",
    "gəncə": "Gəncə", "gence": "Gəncə", "ganja": "Gəncə",
    "sumqayıt": "Sumqayıt", "sumgait": "Sumqayıt",
    "lənkəran": "Lənkəran", "lankaran": "Lənkəran",
}
before_vals = customers["city"].copy()
customers["city"] = customers["city"].str.strip().str.lower().map(CITY_MAP)
unmapped = customers["city"].isna().sum()
changed = (before_vals != customers["city"]).sum()
log("city normallaşdırma", len(customers), len(customers), changed, f"11 variant 4 şəhərə endirildi, uyğunlaşmayan: {unmapped} (ardıcıllıq)")

# ===== ADDIM 4: tarix çevrilməsi =====
orders["order_date"] = pd.to_datetime(orders["order_date"], format="%d.%m.%Y")
log("tarix çevrilməsi", len(orders), len(orders), len(orders), "order_date mətndən datetime tipinə, format dd.mm.yyyy (düzgünlük)")

# ===== ADDIM 5: 2027 tarixləri =====
b = len(orders)
orders = orders[orders["order_date"].dt.year <= 2026]
log("2027 tarixi sil", b, len(orders), b - len(orders), "Data 2026-ya aiddir, gələcək tarix səhvdir (vaxtında olma)")
# ===== ADDIM 6: boş amount =====
b = len(orders)
orders = orders[orders["amount"].notna()]
log("boş amount sil", b, len(orders), b - len(orders), "amount boşdur (N/A), doldurmaq uydurma gəlir yaradar (tamlıq)")
# ===== ADDIM 7: mənfi amount =====
b = len(orders)
orders = orders[orders["amount"] >= 0]
log("mənfi amount sil", b, len(orders), b - len(orders), "Məbləğ mənfi ola bilməz (düzgünlük)")
# ===== ADDIM 8: outlier amount =====
b = len(orders)
orders = orders[orders["amount"] <= 1000]
log("outlier amount sil", b, len(orders), b - len(orders), "amount > 1000, median ~33 olduğu halda qeyri-real (dəqiqlik)")
# ===== ADDIM 9: birləşdirmə =====
merged = orders.merge(customers, on="customer_id", how="left", validate="m:1", indicator=True)
orphans = (merged["_merge"] == "left_only").sum()
log("merge: müştərisi tapılmayan", len(orders), len(merged), orphans, "Müştəri cədvəlində yoxdur, silinmədi, city=Naməlum (tamlıq)")
merged["city"] = merged["city"].fillna("Naməlum")
merged = merged.drop(columns="_merge")
merged.to_csv(f"orders_merged_{ID}.csv", index=False)
print(open(LOG, encoding="utf-8").read())