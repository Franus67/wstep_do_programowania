import time

try:
    sekundy = int(input("Podaj czas odliczania w sekundach: "))
    if sekundy < 0:
        print("Podaj liczbę nieujemną.")
    else:
        for pozostalo in range(sekundy, 0, -1):
            print(f"Pozostało sekund: {pozostalo}")
            time.sleep(1)
        print("Koniec czasu!")
except ValueError:
    print("Błąd: podaj liczbę całkowitą.")