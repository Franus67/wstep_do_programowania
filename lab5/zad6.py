import math


def pole_trojkata_heron(a: float, b: float, c: float) -> float:
    if a <= 0 or b <= 0 or c <= 0:
        raise ValueError("Długości boków trójkąta muszą być dodatnie.")
    if not (a + b > c and a + c > b and b + c > a):
        raise ValueError("Podane odcinki nie spełniają warunku istnienia trójkąta.")

    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


try:
    a = float(input("Podaj długość boku a: "))
    b = float(input("Podaj długość boku b: "))
    c = float(input("Podaj długość boku c: "))

    pole = pole_trojkata_heron(a, b, c)
    print(f"Pole trójkąta o bokach {a}, {b}, {c} wynosi: {pole:.4f}")
except ValueError as e:
    print(f"Nieprawidłowe dane: {e}")
except Exception as e:
    print(f"Wystąpił nieoczekiwany błąd: {e}")