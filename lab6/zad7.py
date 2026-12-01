from datetime import date

miesiace = {
    1: "stycznia",
    2: "lutego",
    3: "marca",
    4: "kwietnia",
    5: "maja",
    6: "czerwca",
    7: "lipca",
    8: "sierpnia",
    9: "września",
    10: "października",
    11: "listopada",
    12: "grudnia",
}

dzisiaj = date.today()
ostatnie_lab = date(2024, 11, 26)
kolokwium = date(2024, 12, 17)

dni_od_lab = (dzisiaj - ostatnie_lab).days
dni_do_kolokwium = (kolokwium - dzisiaj).days

print(
    f"Dzisiaj jest {dzisiaj.day} {miesiace[dzisiaj.month]} {dzisiaj.year} r."
)
print(
    f"Od ostatnich laboratoriów ({ostatnie_lab.day} {miesiace[ostatnie_lab.month]} {ostatnie_lab.year} r.) "
    f"upłynęło {dni_od_lab} dni."
)

if dni_do_kolokwium > 0:
    print(
        f"Do kolokwium ({kolokwium.day} {miesiace[kolokwium.month]} {kolokwium.year} r.) "
        f"pozostało {dni_do_kolokwium} dni."
    )
elif dni_do_kolokwium == 0:
    print(
        f"Kolokwium ({kolokwium.day} {miesiace[kolokwium.month]} {kolokwium.year} r.) odbywa się dzisiaj!"
    )
else:
    print(
        f"Kolokwium ({kolokwium.day} {miesiace[kolokwium.month]} {kolokwium.year} r.) "
        f"odbyło się {abs(dni_do_kolokwium)} dni temu."
    )