import re
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance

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

df = pd.read_csv("data/FINAL Data collected in Bugesera District-Template (1).csv", encoding="cp1252", skip_blank_lines=True)
for c in df.columns:
    if df[c].dtype == object:
        df[c] = df[c].map(clean_text)

df = df[df["Farmer ID"].notna()].copy()
df["Education_Level_std"] = df["Education Level"].replace({"No formal Education": "No formal education"})
df["geo_risk_std"] = df["Reported_Geospatial_Risk"].replace({"Moderate risk Zone": "Moderate risk zone"})
df["ik_bin"] = df["Use of IK_Moisture_Indicator"].replace({"no": "No"}).str.lower().map({"yes": 1, "no": 0})
df["advisory_bin"] = df["Advisory_Access_Binary"].replace({"yes": "Yes"}).str.lower().map({"yes": 1, "no": 0})
df["rotation_reduced_bin"] = df["Rotation_Reduced"].str.lower().map({"yes": 1, "no": 0})
df["HH_Size_num"] = df["HH_Size"].apply(parse_num)
df["Landholding_sqm_num"] = df["Landholding_sqm"].apply(parse_area)
df["Planting_Delay_Days_num"] = df["Planting_Delay_Days"].apply(parse_num)
df["Fertilizer_Used_Kg_num"] = df["Fertilizer_Used_Kg"].apply(parse_num)
df["Reported_Yield_Kg_num"] = df["Reported_Yield_Kg"].apply(parse_yield)
df["Loss_Value_FRW_num"] = df["Loss_Value_FRW"].apply(parse_num)

for col in ["HH_Size_num", "Landholding_sqm_num", "Planting_Delay_Days_num", "Fertilizer_Used_Kg_num", "Reported_Yield_Kg_num", "Loss_Value_FRW_num"]:
    lo, hi = df[col].quantile([0.01, 0.99])
    df[col + "_w"] = df[col].clip(lo, hi)

cat_cols = ["Sector", "Education_Level_std", "Perceived_Risk", "geo_risk_std"]
num_cols = ["ik_bin", "advisory_bin", "HH_Size_num_w", "Landholding_sqm_num_w", "Planting_Delay_Days_num_w", "Fertilizer_Used_Kg_num_w", "Reported_Yield_Kg_num_w", "Loss_Value_FRW_num_w"]

X = df[cat_cols + num_cols]
y = df["rotation_reduced_bin"]

pre = ColumnTransformer([
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")), ("oh", OneHotEncoder(handle_unknown="ignore"))]), cat_cols),
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num_cols),
])

model = Pipeline([
    ("pre", pre),
    ("rf", RandomForestClassifier(n_estimators=400, random_state=42, class_weight="balanced", min_samples_leaf=2)),
])

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_validate(model, X, y, cv=cv, scoring=["accuracy", "precision", "recall", "f1", "roc_auc", "balanced_accuracy"])
print({k: float(v.mean()) for k, v in scores.items() if k.startswith("test_")})

X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, test_size=0.25, random_state=42)
model.fit(X_train, y_train)
perm = permutation_importance(model, X_test, y_test, n_repeats=20, random_state=42, scoring="roc_auc")
print("Permutation importance means:")
for feature, value in sorted(zip(cat_cols + num_cols, perm.importances_mean), key=lambda x: x[1], reverse=True):
    print(feature, round(float(value), 6))
