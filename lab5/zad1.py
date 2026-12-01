def kwadrat(liczba: float) -> float:
    return liczba ** 2


try:
    x = float(input("Podaj liczbę: "))
    wynik = kwadrat(x)
    print(f"Kwadrat liczby {x} wynosi: {wynik}")
except ValueError:
    print("Błąd: podaj poprawną wartość liczbową.")