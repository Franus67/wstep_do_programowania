def srednia(liczby: list[float]) -> float | None:
    if not liczby:
        return None
    return sum(liczby) / len(liczby)


dane = [10, 20, 30, 40, 50]
print(f"Średnia z {dane}: {srednia(dane)}")
print(f"Średnia z pustej listy: {srednia([])}")