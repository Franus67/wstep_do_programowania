import keyword

slowa = ["for", "print", "break", "done", "bad"]

for slowo in slowa:
    print(f"{slowo}: {keyword.iskeyword(slowo)}")