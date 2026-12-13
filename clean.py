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

print(open(LOG, encoding="utf-8").read())