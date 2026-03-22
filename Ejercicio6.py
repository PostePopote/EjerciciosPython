"""Escribe un programa que utilice operadores
de asignación para realizar operaciones como 
incrementar o decrementar el valor de una variable."""

import os
os.system("cls")

# Solicitamos el número al usuario
Valor = float(input("Ingrese un número: "))

# Le permitimos seleccionar si desea incrementar o decrementar el valor y el valor
V1 = float(input("Ingrese el valor a incrementar: "))
V2 = float(input("Ingrese el valor a decrementar: "))

Opcion = input("Desea incrementar o decrementar? Ingrese i para incrementar o d para decrementar: ")

# Usamos los operadores de asignación para realizar la operación elegida
if Opcion == "i":
    Valor += V1
    print(f"El nuevo valor después de incrementar es: {Valor}")
elif Opcion == "d":
    Valor -= V2
    print(f"El nuevo valor después de decrementar es: {Valor}")