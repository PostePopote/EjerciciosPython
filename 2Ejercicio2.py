""" Escribe un programa que muestre
los números del 0 al 4 usando un ciclo while."""

import os
os.system("cls")

# Iniciamos en 0
contador = 0

# Este while al llegar a un numero menor que 5 se detendra y se enseña los numeros
while contador < 5:
    print(contador)
    contador += 1

"""Escribe un programa que solicita al usuario
que ingrese números enteros positivos y muestre
la suma de esos números. La entrada de números
continuará hasta que el usuario ingrese un 
número negativo, momento en el que el programa 
mostrará la suma total."""

inicio = 0
while True:
    numero = int(input("Ingrese un valor entero positivo (o un negativo para terminar):"))
    if numero < 0:
        print("La suma total es:", inicio)
        break
    inicio += numero
    print (inicio)