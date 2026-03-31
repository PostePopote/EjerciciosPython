"""Generador de secuencia Fibonacci:
Pide al usuario que ingrese un número entero positivo.
Genera los primeros n números de la secuencia Fibonacci, donde n es el número ingresado por el usuario.
Muestra la secuencia Fibonacci resultante."""

import os
os.system("cls")

# Dejo que el usuario ingrese hasta que n llegara la secuencia
numero = int(input("Ingrese un número positivo y entero: "))

# Inicia los primeros valores de la secuencia
n1 = 0
n2 = 1

# Si se ingresa un número negativo se notificara. En caso de que sea positivo y mayor que 0 
# El for se encargara de realizar las secuencias hasta llegar a n
# Se usa el end para dividir entre número y número
if numero <= 0:
    print("Debe ingresar un número positivo")
else:
    for n in range(numero):
        print(n1, end=";")
        n3 = n1 + n2
        n1 = n2
        n2 = n3
