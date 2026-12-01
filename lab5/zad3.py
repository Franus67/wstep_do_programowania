def powitanie(imie: str = "Użytkowniku", jezyk: str = "polski") -> None:
    jezyk_znormalizowany = jezyk.strip().lower()

    if jezyk_znormalizowany == "polski":
        print(f"Cześć, {imie}.")
    elif jezyk_znormalizowany == "angielski":
        print(f"Hello, {imie}.")
    elif jezyk_znormalizowany == "niemiecki":
        print(f"Guten Morgen, {imie}.")
    else:
        print(f"Witaj, {imie}.")


powitanie()
powitanie("Anna")
powitanie("John", "angielski")
powitanie("Hans", "niemiecki")
powitanie(imie="Elena", jezyk="hiszpański")