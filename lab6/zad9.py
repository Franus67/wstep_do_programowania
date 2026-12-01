import inspect
import keyword
import math

moduly = {
    "math": math,
    "tuple": tuple,
    "keyword": keyword,
}

for nazwa, modul in moduly.items():
    funkcje = [
        attr
        for attr in dir(modul)
        if not attr.startswith("_") and inspect.isroutine(getattr(modul, attr))
    ]
    print(f"\nModuł {nazwa} ({len(funkcje)}):")
    print(", ".join(funkcje) if funkcje else "Brak funkcji")