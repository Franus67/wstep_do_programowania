import random

pula = list(range(1, 50))
wylosowane = sorted(random.sample(pula, 6))
print("Wylosowane liczby w Dużym Lotku:", wylosowane)