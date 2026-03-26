"""crearemos un programa que verifica si
un número ingresado por el usuario es positivo,
negativo o cero, y también si es un número par o impar."""

import os
os.system("cls")

# solicitamos que se ingrese un número
n = int(input("Ingrese un número: "))

# Verificacion del número ingresado. Verificara si el número es
# postivo, negativo o cero, tambien verifica si es par o impar
if n > 0:
    if n % 2 == 0:
        print(f"El número {n} es positivo y par.")
    else:
        print(f"El número {n} es positivo e impar.")
elif n < 0:
    if n % 2 == 0:
        print(f"El número {n} es negativo y par.")
    else:
        print(f"El número {n} es negativo e impar.")
else:
    print(f"El número {n} es cero.")
