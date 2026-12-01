import pandas as pd

df_pracownicy = pd.DataFrame(
    {
        "id_pracownika": [1, 2, 3, 4, 5],
        "imie": ["Anna", "Jan", "Katarzyna", "Tomasz", "Michał"],
        "nazwisko": ["Kowalska", "Nowak", "Wiśniewska", "Kaczmarek", "Zieliński"],
        "stanowisko": [
            "Manager",
            "Programista",
            "Konsultant",
            "Programista",
            "Manager",
        ],
        "wiek": [35, 28, 40, 30, 45],
        "pensja": [8000, 4500, 6000, 5500, 7000],
    }
)

print("a) Pensja > 5000 PLN:")
print(df_pracownicy[df_pracownicy["pensja"] > 5000])

print("\nb) Sortowanie według wieku:")
print(df_pracownicy.sort_values(by="wiek", ascending=True))

print("\nc) Średnia pensja według stanowiska:")
print(df_pracownicy.groupby("stanowisko")["pensja"].mean())

df_awanse = pd.DataFrame(
    {
        "id_pracownika": [2, 3],
        "nowe_stanowisko": ["Senior Programista", "Senior Konsultant"],
        "nowa_pensja": [7500, 8200],
    }
)

df_polaczony = pd.merge(df_pracownicy, df_awanse, on="id_pracownika", how="left")
print("\nd) Połączenie po id_pracownika:")
print(df_polaczony)

df_polaczony.to_csv("pracownicy_wynik.csv", index=False)

df_wczytany = pd.read_csv("pracownicy_wynik.csv")
print("\ne/f) Wczytany CSV:")
print(df_wczytany)
print(df_wczytany.info())