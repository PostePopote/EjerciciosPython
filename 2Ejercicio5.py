""""Escribe un programa que recorra una lista de 
frutas y muestre cada fruta.
Agregar otras frutas a la lista.
Escribe un programa verifique si una fruta 
específica está en una lista de frutas y muestra
un mensaje correspondiente."""

import os
os.system("cls")

lista = [
    "Manzana", "Pera", "Frutilla", "Arandano", "Frambuesa", "Kiwi", "Tomate", "Limon"
]

# Mostrar frutas
for i in range(len(lista)):
    print(lista[i])

# Agregamos frutas a eleccion del usuario
agregar = input("Ingrese una nueva fruta (Use Fin para finalizar): ")

# Si se escribe Fin dara como finalizado el while
while agregar != "Fin":
    lista.append(agregar)
    agregar = input("Ingrese una nueva fruta: ")

# Le pedimos al usuario que eliga la fruta por verificar
buscar = input("Ingrese una fruta para buscar: ")

if buscar in lista:
    print(f"La fruta {buscar} SI está en la lista")
else:
    print(f"La fruta {buscar} NO está en la lista")