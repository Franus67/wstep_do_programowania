import pandas as pd

df = pd.read_csv(
    "demografia.csv",
    decimal=",",
    na_values=["NA", "n/a", "NaN", "", "."],
)
df["KRAJE"] = df["KRAJE"].str.strip()

idx_2022 = df["2022"].idxmax(skipna=True)
kraj_2022 = df.loc[idx_2022, "KRAJE"]
wartosc_2022 = df.loc[idx_2022, "2022"]

print(f"Największy przyrost w 2022 r.: {kraj_2022} ({wartosc_2022})")