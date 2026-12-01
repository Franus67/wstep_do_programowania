def oblicz_bmi(waga_kg: float, wzrost_m: float) -> float:
    if waga_kg <= 0 or wzrost_m <= 0:
        raise ValueError("Waga i wzrost muszą być większe od zera.")
    return waga_kg / (wzrost_m ** 2)


def klasyfikuj_bmi(bmi: float) -> str:
    if bmi < 18.5:
        return "niedowaga"
    elif bmi < 25.0:
        return "pożądana masa ciała"
    elif bmi < 30.0:
        return "nadwaga"
    elif bmi < 35.0:
        return "otyłość I stopnia"
    elif bmi < 40.0:
        return "otyłość II stopnia"
    else:
        return "otyłość III stopnia"


try:
    waga = float(input("Podaj wagę w kilogramach (np. 70): "))
    wzrost = float(input("Podaj wzrost w metrach (np. 1.75): "))

    bmi = oblicz_bmi(waga, wzrost)
    kategoria = klasyfikuj_bmi(bmi)

    print(f"Twoje BMI wynosi: {bmi:.2f}")
    print(f"Zakres BMI: {kategoria}.")
except ValueError as e:
    print(f"Błąd danych: {e}")