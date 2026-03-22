"""Escribe un programa que recorra una lista
de números y muestre si cada número es par o impar."""

import os
os.system("cls")

# Haccemos la lista
lista = [1, 2, 3, 4 , 5 , 6]

# Hacemos un for para recorrer la lista. Si se puede dividir en 2 y da 0 es par. Si no, Es impar
for nun in lista:
    if nun % 2 == 0:
        print(f"El número {nun} es par.")
    else:
        print(f"El número {nun} es impar.")