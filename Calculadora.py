"""Calculadora de descuento de compra:
Solicita al usuario que ingrese el precio original del artículo y el porcentaje de descuento.
Calcula el precio final después del descuento.
Muestra el precio final al usuario."""

import os
os.system("cls")

# Pido el precio y el descuento al usuario
precio = float(input("Ingrese el precio del producto: "))
descuento = int(input("Ingrese el numero del descuento: "))

# Lo divido para tener el 0.X del descuento
desc_Coma = descuento / 100

# Hago la operacion del descuento
precioF = precio - (precio * desc_Coma)
# Enseño el precio final
print(f"El precio final queda en {precioF}")