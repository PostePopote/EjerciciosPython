"""Conversor de temperaturas:
Pide al usuario que ingrese una temperatura en grados Celsius.
Convierte la temperatura a grados Fahrenheit utilizando la fórmula: Fahrenheit = (Celsius * 9/5) + 32.
Imprime la temperatura en grados Fahrenheit."""

import os
os.system("cls")

# Pido la temperatura en celcius
celcius = float(input("Ingrese la temperatura en celcius: "))
# Tomo la formula de conversion y paso los celcius a Fahrenheit y asi los imprimo
fahren = (celcius * 9.5) + 32
print(f"La temperatura ingresada en Fahrenheit es de {fahren}")