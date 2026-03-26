"""Escribe un programa que tome dos cadenas de
texto (strings) como entrada del usuario y las
concatene, luego imprime el resultado."""

import os
os.system("cls")

# Pedimos que la persona ingrese los textos
Texto1= input("Ingrese el primer texto: ")
Texto2= input("Ingrese el segundo texto: ")

# Los concatenamos y lo mostramos
print(f"La combinacion es: {Texto1} {Texto2}")