import random

try:
    dol = float(input("Podaj dolną granicę przedziału: "))
    gora = float(input("Podaj górną granicę przedziału: "))

    if dol > gora:
        print("Błąd: dolna granica nie może być większa od górnej.")
    elif dol <= 0:
        print("Błąd: dla dodatniej średniej geometrycznej liczby muszą być większe od zera.")
    else:
        krotka = tuple(random.uniform(dol, gora) for _ in range(10))
        iloczyn = 1.0
        for element in krotka:
            iloczyn *= element
        srednia_geometryczna = iloczyn ** (1 / len(krotka))

        print("Wylosowana krotka:", tuple(round(x, 4) for x in krotka))
        print(f"Średnia geometryczna: {srednia_geometryczna:.4f}")
except ValueError:
    print("Błąd: podaj poprawne wartości liczbowe.")