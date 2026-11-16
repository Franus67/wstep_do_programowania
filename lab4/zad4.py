import string

zdanie = input("Wpisz zdanie: ").lower()

litery_w_zdaniu = set(znak for znak in zdanie if znak.isalpha())
print(sorted(litery_w_zdaniu))

alfabet = set(string.ascii_lowercase)
brakujace = alfabet - litery_w_zdaniu
print(sorted(brakujace))