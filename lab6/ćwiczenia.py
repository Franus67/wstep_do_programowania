import f_mat

print("A - import modułu:")
print("kwadrat(10):", f_mat.kwadrat(10))
print("szescian(3):", f_mat.szescian(3))
print("dodaj(10, 5):", f_mat.dodaj(10, 5))

from f_mat import kwadrat, szescian, dodaj

print("\nB - import wybranych funkcji:")
print("kwadrat(10):", kwadrat(10))
print("szescian(3):", szescian(3))
print("dodaj(10, 5):", dodaj(10, 5))