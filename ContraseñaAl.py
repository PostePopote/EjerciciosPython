"""Generador de contraseñas aleatorias:
Solicita al usuario que ingrese la longitud deseada para la contraseña.
Genera una contraseña aleatoria con la longitud especificada.
Utiliza caracteres alfanuméricos y caracteres especiales para mayor seguridad.
Muestra la contraseña generada al usuario."""

import random

import os
os.system("cls")

# Hago una lista con mayusculas, minusculas, especiales y digitos. No esta incluida la ñ
mayus = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
minus = "abcdefghijklmnopqrstuvwxyz"
especiales = "!@#$%^&*()-_=+|;:,.<>?/"
digitos = "0123456789"

# Pedimos al usuario que tan larga quiere la contraseña
largo = int(input("Que tanta larga quiere la contraseña?: "))

# Aca se guardara la contraseña
contraseña = ""

# Junto todo para luego en el for hacer un random choice
todos = mayus + minus + especiales + digitos

# En este for se hara la contraseña. Se finalizara una vez alcance el número de longitud
# Se selecciona de forma aleatoria un caracter de "todos" y se lo suma a contraseña
for i in range(largo):
    caracter = random.choice(todos)
    contraseña += caracter

print(contraseña)