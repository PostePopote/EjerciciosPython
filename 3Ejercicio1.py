"""Define una lista de diccionarios que represente información personal.
nombre,edad. Luego, accede a elementos específicos de la lista, 
como el primer diccionario, el nombre  de la primera persona y la edad de la 
segunda persona, para finalmente imprimir los resultados en la consola.
Del punto 1, recorrer y mostrar k,v
Funciones:
Definir función, parámetros, retorno,
capturar un valor o varios
Contar las palabras
Verificación de Palíndromos
Lambda para sumar, potencia
map() con lamba"""

import os
os.system("cls")

# Creo un diccionario
dic = [
    {"Nombre": "Carlos", "Edad": 15}, 
    {"Nombre": "Carl Jhonson", "Edad": 17}
    ]

# Imprimo el nombre del primero y luego la edad del segundo
print(dic[0]["Nombre"])
print(dic[1]["Edad"])

# Recorro el diccionario entero e imprimo el nombre y edad de cada uno
for per in dic:
    print(per["Nombre"], per["Edad"])
# Recorro cada diccionario mosntrando el valor k y el v (k=clave y v=valor)
for per1 in dic:
    for k, v in per1.items():
        print(k, ":", v)

# pedimos que el usuario nos de una frase
frase = input("Ingrese una frase: ")

# Hacemos una funcion donde la frase se va a splitear y luego contar las palabras
def contarP(texto):
    return len(texto.split())
print(f"La cantidad de palabras es de: {contarP(frase)}")

# Pedimos al usuario que nos de una palabra para verificar si es palindromo
palabra = input("Ingrese una palabra para ver si es palindromo: ")

# Esta funcion lo que hace es primero poner todo en minusculas y luego verificar si es palindromo
# devolvera true y en caso que no lo sea da false
def palindromo(texto):
    texto = texto.lower()
    return texto == texto[::-1]

print(f"¿Es palindromo? {palindromo(palabra)}")

# Creamos una lista de valores
numb = [1, 2, 3, 4, 5, 6]

# Se hace la suma y la potencia al ser llamadas
suma = lambda a, b: a + b
potencia = lambda a, b: a ** b
# Uso la lista de numeros de numb y hago la suma y potencia a aquellos valores que esten en las posiciones pedidas
print(suma(numb[0], numb[5]))
print(potencia(numb[1], numb[3]))

# Creo una variable llamada aldos donde se utiliza list para crear una nueva lista
# la nueva lista sera el resultado de todos los valores guardados en numb elevados a la dos
aldos = list(map(lambda x: x ** 2, numb))
print(aldos)