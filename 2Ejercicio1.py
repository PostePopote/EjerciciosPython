"""Escribe un programa que identifique el color
de un objeto y muestre un mensaje según el color."""

import os
os.system("cls")

# Pedimos que ingrese un color
color = input("Introduce un color:").lower()

# Guardamos un color predeterminado
col = "Verde"

# Comprobamos si el color que ingreso el usuario es el correcto, en caso de no serlo, se le da otro try
if color == col.lower():
    print("El color es verde")
else:
    print("El color no es verde, intentelo de nuevo")
    color = input("Introduce un color:").lower()
    if color == col.lower():
        print("El color es verde")
    else:        
        print("El color no es correcto, intentelo de nuevo")