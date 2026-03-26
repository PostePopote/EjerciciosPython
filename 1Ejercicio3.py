"""Escribe un programa que realice operaciones
aritméticas simples, como suma, resta, 
multiplicación y división, utilizando 
números enteros y flotantes."""

import os
os.system("cls")

# Pedimos los números
Num1 = float(input("Ingrese el primer número: "))
Num2 = float(input("Ingrese el segundo número: "))

# Se realizan las operaciones
Suma = Num1 + Num2
Resta = Num1 - Num2
Multiplicacion = Num1 * Num2
Division = Num1 / Num2 if Num2 != 0 else "No se puede dividir por cero"

# Se enseña el resultado de cada una
print(f"La suma es: {Suma}, la resta es: {Resta}, la multiplicación es: {Multiplicacion}, y la división es: {Division}.")