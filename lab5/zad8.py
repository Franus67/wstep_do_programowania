def wyswietl_parametry(*args) -> None:
    if not args:
        print("Nie podano żadnych argumentów.")
        return

    print("Przekazane wartości:")
    for indeks, wartosc in enumerate(args, start=1):
        print(f"  {indeks}. {wartosc}")


wyswietl_parametry(10, "jabłko", 3.14, True)
wyswietl_parametry()