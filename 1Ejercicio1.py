"""1. Escribe un programa que imprima un 
mensaje personalizado en la pantalla
utilizando la función print()."""

import os
os.system("cls")

# Solicitamos el mensaje
Mensaje = input("Ingrese su mensaje personalizado:")
# Le enseñamos el mensaje
print(f"Su mensaje personalizado es: {Mensaje}")