imiona = ["Kamil", "Anna", "Zofia", "Piotr"]

imiona.sort()
print(imiona)

imiona.append("Michał")
imiona.append("Ewa")
ostatnia_osoba = imiona.pop()
print(ostatnia_osoba, imiona)

imiona.insert(2, "Jan")
print(imiona)

imiona.reverse()
imiona = imiona * 2
print(imiona)