def maksimum_parametry(*args):
    if not args:
        return None

    najwieksza = args[0]
    for element in args[1:]:
        if element > najwieksza:
            najwieksza = element
    return najwieksza


print("Maksimum:", maksimum_parametry(4, 99, -12, 42, 17))
print("Maksimum:", maksimum_parametry("zebra", "kot", "pies"))
print("Maksimum (brak argumentów):", maksimum_parametry())