def potega_rekurencyjna(a: float, n: int) -> float:
    if n == 0:
        return 1
    if n < 0:
        return 1 / potega_rekurencyjna(a, -n)
    return a * potega_rekurencyjna(a, n - 1)


try:
    podstawa = float(input("Podaj podstawę potęgi (a): "))
    wykladnik = int(input("Podaj wykładnik potęgi (n, liczba całkowita): "))

    if podstawa == 0 and wykladnik < 0:
        print("Błąd: zero nie może być podniesione do ujemnej potęgi.")
    else:
        wynik = potega_rekurencyjna(podstawa, wykladnik)
        print(f"{podstawa} ^ {wykladnik} = {wynik}")
except ValueError:
    print("Błąd: podaj poprawne liczby (a – zmiennoprzecinkowa/całkowita, n – całkowita).")