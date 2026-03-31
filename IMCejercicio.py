"""Calculadora de índice de masa corporal (IMC):
- Solicita al usuario que ingrese su peso en kg y su altura en metros.
- Calcula el IMC utilizando la fórmula: IMC = peso / (altura * altura).
- Muestra el IMC calculado y una categoría de peso según el IMC (talla s, talla m, talla l, talla xl).
S	62 - 70 kg	1,72 - 1,78 m
M	70 - 78 kg	1,75 - 1,81 m
L	78 - 86 kg	1,78 - 1,84 m
XL	86 - 94 kg	1,81 - 1,87 m"""

import os
os.system("cls")

# Pido su peso y altura
peso = float(input("Ingrese su peso en kg: "))
altura = float(input("Ingrese su estatura en metros: "))
# Calculo su imc
imc = peso / (altura ** 2)
# Pongo los valores para definir la talla de la persona
if 62 <= peso < 70:
    talla = "S"
elif 70 <= peso < 78:
    talla = "M"
elif 78 <= peso < 86:
    talla = "L"
elif 86 <= peso < 94:
    talla = "XL"
else:
    talla = "Fuera de rango"
print(f"Tu IMC {imc} y tu talla es {talla}")