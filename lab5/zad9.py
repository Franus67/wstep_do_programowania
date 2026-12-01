def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("Indeks n musi być liczbą całkowitą nieujemną.")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


try:
    n = int(input("Podaj numer wyrazu ciągu Fibonacciego (n >= 0): "))
    print(f"F({n}) = {fibonacci(n)}")
except ValueError as e:
    print(f"Błąd: {e}")

print("Pierwsze 10 wyrazów:", [fibonacci(i) for i in range(10)])