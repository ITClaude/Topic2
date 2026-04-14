import pandas as pd
from scipy.stats import chi2_contingency, mannwhitneyu

df = pd.read_csv("data/FINAL Data collected in Bugesera District-Template (1).csv", encoding="cp1252", skip_blank_lines=True)
df = df[df["Farmer ID"].notna()].copy()

print("Rows used:", len(df))
print("\nSector counts:")
print(df["Sector"].value_counts(dropna=False))

print("\nPerceived risk vs rotation:")
ct = pd.crosstab(df["Perceived_Risk"], df["Rotation_Reduced"])
print(ct)
print(chi2_contingency(ct))

print("\nMann-Whitney check for yield by rotation group:")
a = pd.to_numeric(df.loc[df["Rotation_Reduced"] == "Yes", "Reported_Yield_Kg"], errors="coerce").dropna()
b = pd.to_numeric(df.loc[df["Rotation_Reduced"] == "No", "Reported_Yield_Kg"], errors="coerce").dropna()
print(mannwhitneyu(a, b, alternative="two-sided"))
