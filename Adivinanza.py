"""Juego de adivinanza de números:
Pide al usuario que adivine el número.
Proporciona pistas al usuario si el número es demasiado alto o demasiado bajo.
Continúa solicitando al usuario que adivine hasta que lo haga correctamente.
Muestra el numero de intentos necesarios para adivinar."""

import os
os.system("cls")

# Intentos inician en 0
tries = 0

# Es un juego de a dos por lo tanto uno debe ingresar un número que no se vera y luego el otro debera intentar
print("Solicite a un compañera que seleccione un numero del 1 al 100. Ganara quien adivine en menos intentos el numero")
numero = int(input("Ingrese el numero secreto: "))

# Cada vez que ingrese un número se le sumara al contador. Se dara el anuncio si es muy bajo o muy alto. Si acierta se le notificara
while True:
    intento = int(input("Adivina adivinador el numero secreto: "))
    tries += 1
        
    if intento < numero:
        print("Muy chiquitito, el numero es más alto. Intentalo de nuevo")
    elif intento > numero:
        print("Muy grande, el numero es más bajo. Intentalo de nuevo")
    else:
        print("¡Vamooooo! Que capo que sos! Adivinazte el numero")
        break

# Enseñamos cuantos intentos tardo
print(f"Te tomo un total de {tries} tries.")