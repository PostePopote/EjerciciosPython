"""Integrador:Escribe un programa que permita a un usuario crear
una lista de nombres. El programa continuará pidiendo
nombres hasta que el usuario ingrese "fin". Luego, 
el programa mostrará la lista de nombres en orden alfabético,
indicará cuántos nombres empiezan con la letra 'A' o 'E', 
y mostrará si un nombre específico está en la lista."""

import os
os.system("cls")

# Creamos una lista vacia
lista = []

# Aqui le pedimos al usuario que ingrese los nombres o use Fin para dejar de ingresar
agregar = input("Ingrese un nuevo nombre o ponga Fin para finalizar: ")

# Si se escribe Fin dara como finalizado el while
while agregar != "Fin":
    lista.append(agregar)
    agregar = input("Ingrese un nuevo nombre o ponga Fin para finalizar: ")

# Ordenamos la lista y la enselamos
lista.sort()
print(f"La lista queda de la siguiente forma: {lista}")

# Contadors y los iniciamos en 0
contadorA = 0
contadorE = 0

# Hacemos un for para que recorra la lista junto a que buscamos cuantos nombres empiezan con A y E. 
# Solo tomara las mayusculas y que esten en la primera posicion
for nombre in lista:
    if nombre[0] == "A":
        contadorA += 1
    elif nombre[0] == "E":
        contadorE += 1

# Enseñamos la cantidad de nombres que empiezan con A Y E
print(f"Hay {contadorA} nombres que empiezan con A")
print(f"Hay {contadorE} nombres que empiezan con E")

# Hacemos que el usuario pueda buscar el nombre
buscar = input("Que nombre desea buscar en la lista? ")

# Hacemos un if donde recorremos la lista y se buscara el nombre
if buscar in lista:
    print(f"El nombre {buscar} si aparece en la lista")
else:
    print(f"El nombre {buscar} no se encuentra en la lista")