import pandas as pd

df = pd.read_csv(
    "demografia.csv",
    decimal=",",
    na_values=["NA", "n/a", "NaN", "", "."],
)
df["KRAJE"] = df["KRAJE"].str.strip()

dane_bez_krajow = df.drop(columns=["KRAJE"])
najwiekszy_rok = dane_bez_krajow.max().idxmax()
najwiekszy_wiersz = dane_bez_krajow[najwiekszy_rok].idxmax()

kraj = df.loc[najwiekszy_wiersz, "KRAJE"]
wartosc = df.loc[najwiekszy_wiersz, najwiekszy_rok]

print(
    f"Największy przyrost we wszystkich latach: {kraj} "
    f"(rok: {najwiekszy_rok}, wartość: {wartosc})"
)