"""crear un programa que le pida al usuario
nombre, edad y ciudad de residencia, realizar 
cálculos basados en la edad, y luego mostrará la información en pantalla 
(# Pedir al usuario que ingrese su nombre
# Pedir al usuario que ingrese su edad
# Pedir al usuario que ingrese su ciudad de residencia
# Calcular el año de nacimiento
# Saludar al usuario y mostrar la información
# Comprobar si la edad es mayor de 18 años
# Comprobar si la edad es un múltiplo de 5)."""

import os
os.system("cls")

# Solicitamos al usuario sus datos
Nombre = input("Ingrese su nombre:")
Edad = int(input("Ingrese su edad:"))
Ciudad = input("Ingrese su ciudad de residencia:")
Nacimiento = 2026 - Edad
print(f"Hola {Nombre}, naciste en el año {Nacimiento} y vives en {Ciudad}.")

# Verificamos si es mayor de edad y si su edad es un múltiplo del número 5.
if Edad >= 18:
    print("Eres mayor de edad.")
else:
    print("Eres menor de edad.")

if Edad % 5 == 0:
    print("Tu edad es un múltiplo de 5.")
else:
    print("Tu edad no es múltiplo de 5.")