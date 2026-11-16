imie = input("Podaj imię: ")
print(f"Witaj {imie}")

wiek = input("Podaj wiek: ")
print(f"Twój wiek to: {wiek}")

dane = input("Podaj imię i nazwisko: ").split()
if len(dane) >= 2:
    inicjaly = dane[0][0].upper() + dane[1][0].upper()
    print(inicjaly)

lancuch = input("Podaj tekst: ")
print(lancuch * 5)

l1 = input("Łańcuch 1: ")
l2 = input("Łańcuch 2: ")
l3 = l1 + l2
print(l3)

l4 = input("Łańcuch 3: ")
l5 = input("Łańcuch 4: ")
l6 = l4[:len(l4)//2] + l5[len(l5)//2:]
print(l6)