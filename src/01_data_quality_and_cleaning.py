import re
from pathlib import Path
import json
import numpy as np
import pandas as pd

CSV_PATH = Path("data/FINAL Data collected in Bugesera District-Template (1).csv")
OUT_DIR = Path("results/tables")
OUT_DIR.mkdir(parents=True, exist_ok=True)

def clean_text(x):
    if pd.isna(x):
        return np.nan
    s = str(x).strip()
    if s == "" or s.lower() in {"x", "na", "n/a", "nan"}:
        return np.nan
    return s

def parse_num(x):
    if pd.isna(x):
        return np.nan
    s = str(x).strip().lower().replace(",", "")
    m = re.search(r"-?\d+(?:\.\d+)?", s)
    return float(m.group()) if m else np.nan

def parse_area(x):
    if pd.isna(x):
        return np.nan
    s = str(x).strip().lower().replace(",", "")
    m = re.search(r"(\d+(?:\.\d+)?)", s)
    if not m:
        return np.nan
    val = float(m.group(1))
    return val * 10000 if "ha" in s else val

def parse_yield(x):
    if pd.isna(x):
        return np.nan
    s = str(x).strip().lower().replace(",", "")
    m = re.search(r"(\d+(?:\.\d+)?)", s)
    if not m:
        return np.nan
    val = float(m.group(1))
    return val * 1000 if "ton" in s else val

df = pd.read_csv(CSV_PATH, encoding="cp1252", skip_blank_lines=True)
for c in df.columns:
    if df[c].dtype == object:
        df[c] = df[c].map(clean_text)

for col in ["HH_Size", "Planting_Delay_Days", "Fertilizer_Used_Kg", "Loss_Value_FRW", "Year loss occurred"]:
    df[col + "_num"] = df[col].apply(parse_num)

df["Landholding_sqm_num"] = df["Landholding_sqm"].apply(parse_area)
df["Reported_Yield_Kg_num"] = df["Reported_Yield_Kg"].apply(parse_yield)

dfv = df[df["Farmer ID"].notna()].copy()
dfv["landholding_ha"] = dfv["Landholding_sqm_num"] / 10000
dfv["yield_kg_per_ha"] = dfv["Reported_Yield_Kg_num"] / dfv["landholding_ha"]

preview_cols = [
    "Farmer ID", "Sector", "HH_Size_num", "Landholding_sqm_num",
    "Reported_Yield_Kg_num", "yield_kg_per_ha", "Loss_Value_FRW_num"
]
dfv[preview_cols].head(50).to_csv(OUT_DIR / "cleaned_dataset_preview.csv", index=False)

audit = {
    "raw_rows": int(len(df)),
    "valid_rows_used_for_analysis": int(len(dfv)),
    "blank_trailing_rows_removed": int(len(df) - len(dfv)),
    "columns": int(df.shape[1]),
}
(OUT_DIR / "data_quality_audit_from_script.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
print("Cleaning complete.")
