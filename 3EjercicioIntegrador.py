"""Integrador: Crear programa que permita al usuario agregar tareas con descripción, 
fecha límite y prioridad, así como mostrar la lista de tareas. 
Este menú se repite hasta que el usuario elige salir."""

import os
os.system("cls")

# Creo una variable que sera el diccionario vacio
tareas = []

# El while estara constantemente activo hasta que se rompa
while True:
    # Pedimos que ingresu su nombre
    usuario = input("Ingrese su nombre de usuario: ")
    # Damos la bienvenida
    menu = input(f"Bienvenido {usuario}, seleccione que haremos. \n1)Agregar Tarea \n2)Ver Tareas \n3)Finalizar tarea \nFin)Cerrar Sesion \nSeleccion:")

# Si el usuario utiliza el 1 se podra agregar las tares y las mismas se subiran en el diccionario de tareas
    if menu == "1":
        tarea = input("Nombre de la tarea: ")
        dia = input("Ingrese el día: ")
        mes = input("Ingrese el número del mes: ")
        prioridad = input("Agregue la prioridad de la tarea: ")
        tareas.append({
        "Nombre": tarea,
        "Fecha limite": f"{dia}/{mes}",
        "Prioridad": prioridad
    })
# Al elegir 2 se enseñara el número correspondiente de la tarea junto a su nombre, fecha limite y prioridad
    elif menu == "2":
        print("Lista de TAREAS")
        for i, v in enumerate(tareas):
            print(f"{i}. {v['Nombre']}, {v['Fecha limite']}, {v['Prioridad']}")
# Eligiendo la tercera opcion el usuario poseera la capacidad de eliminar una tarea, en caso de que sea un valor invalido
# Se le avisara al usuario que no se encontro dicha tarea
    elif menu == "3":
        borrar = int(input("Seleccione el número de la tarea que desea borrar: "))
        if 0 <= borrar < len(tareas):
            tareas.pop(borrar)
            print("Tarea eliminada")
        else:
            print("Tarea no encontrada")
# Al poner Fin simplemente el programa finalizara
    elif menu == "Fin":
        print(f"Cerrando sesion, tenga un buen día {usuario}")
        break