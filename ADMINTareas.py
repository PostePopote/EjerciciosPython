"""Administrador de tareas:
Permite al usuario agregar tareas con una descripción y una fecha de vencimiento.
Muestra la lista de tareas agregadas.
Permite al usuario marcar una tarea como completada y eliminar tareas de la lista."""

import os
os.system("cls")

# Creo una variable que sera el diccionario vacio
tareas = []

# Pedimos que ingresu su nombre
usuario = input("Ingrese su nombre de usuario: ")

# El while estara constantemente activo hasta que se rompa
while True:
    # Damos la bienvenida
    menu = input(f"Bienvenido {usuario}, seleccione que haremos. \n1)Agregar Tarea \n2)Ver Tareas \n3) Marcar como completa una tarea \n4)Finalizar tarea \nFin)Cerrar Sesion \nSeleccion:")

# Si el usuario utiliza el 1 se podra agregar las tares y las mismas se subiran en el diccionario de tareas
    if menu == "1":
        tarea = input("Nombre de la tarea: ")
        dia = input("Ingrese el día: ")
        mes = input("Ingrese el número del mes: ")
        desc = input("Ingrese la descripción: ")
        prioridad = input("Agregue la prioridad de la tarea: ")
        term = "Sin hacer"
        tareas.append({
        "Nombre": tarea,
        "Fecha limite": f"{dia}/{mes}",
        "Prioridad": prioridad,
        "Descripcion": desc,
        "Estado": term
    })
# Al elegir 2da se enseñara el número correspondiente de la tarea junto a su nombre, fecha limite y prioridad
    elif menu == "2":
        print("Lista de TAREAS")
        for i, v in enumerate(tareas):
            print(f"{i}. {v['Nombre']}, {v['Fecha limite']}, {v['Prioridad']}, {v['Descripcion']}, {v['Estado']}")
# Si se elige la 3ra opcion el usuario debera poner el número de la tarea correspondiente  para marcar como lista
    elif menu == "3":
        marcar = int(input("Ingrese el número de la tarea la cual desea marcar como completada: "))
        if 0 <= marcar < len(tareas):
            tareas[marcar]["Estado"] = "Terminada"
            print("La tarea fue marcada como finalizada")
        else:
            print("Tarea no encontrada")
# Eligiendo la 4ta opcion el usuario poseera la capacidad de eliminar una tarea, en caso de que sea un valor invalido
# Se le avisara al usuario que no se encontro dicha tarea
    elif menu == "4":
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