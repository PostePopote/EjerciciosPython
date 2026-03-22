""" Escribe un programa que recorra una cadena de 
texto y cuente cuántas veces aparece la letra 'a' en la cadena."""

import os
os.system("cls")

texto = "Hola, buenas tardes, soy Bellota"

contador = 0

for i in range(len(texto)):
    if texto[i] == "a":
        contador += 1
print(f"La cantidad que se repite la a es de {contador}")