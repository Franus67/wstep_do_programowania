import pandas as pd

df_studenci = pd.DataFrame(
    {
        "nr_albumu": [1, 2, 3, 4, 5],
        "imie": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
        "nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
        "ocena": [4.5, 3.0, 5.0, 4.0, 2.5],
        "wiek": [22, 21, 24, 23, 25],
    }
)

print("a) Ocena > 4:")
print(df_studenci[df_studenci["ocena"] > 4])

print("\nb) Sortowanie według wieku:")
print(df_studenci.sort_values(by="wiek", ascending=True))

print("\nc) Średni wiek według ocen:")
print(df_studenci.groupby("ocena")["wiek"].mean())

df_poprawa = pd.DataFrame(
    {
        "nr_albumu": [2, 5],
        "ocena_poprawa": [3.5, 3.0],
    }
)

df_wyniki = pd.merge(df_studenci, df_poprawa, on="nr_albumu", how="left")
print("\nd) Połączenie z poprawą po nr_albumu:")
print(df_wyniki)

df_wyniki.to_csv("studenci_wyniki.csv", index=False)

df_wczytany = pd.read_csv("studenci_wyniki.csv")
print("\ne/f) Wczytany CSV:")
print(df_wczytany)

nowy_student = pd.DataFrame(
    [
        {
            "nr_albumu": 6,
            "imie": "Piotr",
            "nazwisko": "Zając",
            "ocena": 5.0,
            "wiek": 22,
            "ocena_poprawa": None,
        }
    ]
)
df_wczytany = pd.concat([df_wczytany, nowy_student], ignore_index=True)
print("\ng) Po dodaniu nowego studenta:")
print(df_wczytany)

print("\nh) Unikalne oceny:", df_wczytany["ocena"].unique())
print("i) Liczba studentów z oceną 5:", (df_wczytany["ocena"] == 5.0).sum())