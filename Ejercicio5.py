"""Escribe un programa que compare dos números
y muestre si son iguales o no utilizando operadores
de comparación (por ejemplo, ==, !=)"""

# Pedimos que el usuario ingrese los números
Num1 = float(input("Ingrese el primer número: "))
Num2 = float(input("Ingrese el segundo número: "))

# Comparamos ambos números entre sí
if Num1 == Num2:
    print("Los números son iguales.")
elif Num1 != Num2:
    print("Los números no son iguales.")
