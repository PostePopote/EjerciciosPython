"""Modificar la Función agregar_tarea:
Añadir un nuevo parámetro opcional llamado completada a la función agregar_tarea.
Por defecto, establecer el valor de completada en False para indicar que la tarea no está completada inicialmente.
Agregar la Función marcar_completada:
Crear una nueva función llamada marcar_completada que acepte la lista de tareas como argumento.
Solicitar al usuario que ingrese el número de índice de la tarea que desea marcar como completada.
Si el índice es válido, cambiar el valor del campo completada de la tarea correspondiente a True.
Imprimir un mensaje indicando que la tarea ha sido marcada como completada.
Si el índice es inválido, imprimir un mensaje de error.
Modificar la Función mostrar_tareas:
Añadir un nuevo parámetro opcional llamado completadas a la función mostrar_tareas.
Si completadas es True, mostrar solo las tareas completadas.
Si completadas es False, mostrar solo las tareas no completadas.
Si completadas no se proporciona o es None, mostrar todas las tareas como se hacía anteriormente.
Actualizar el Menú Principal:
Agregar una nueva opción en el menú principal para "Marcar tarea como completada".
Asociar esta opción con la llamada a la función marcar_completada.
Probar y Depurar:
Ejecutar el programa y probar todas las funcionalidades nuevas y existentes.
Depurar cualquier error o comportamiento inesperado que encuentres.
Entrega:
Cuando hayas completado la implementación y depuración, ejecuta el programa y asegúrate de que todas las 
funcionalidades funcionen correctamente.
Adjunta el archivo Python con tu implementación y una breve descripción de cualquier problema que hayas 
encontrado y cómo lo solucionaste."""

import os
os.system("cls")

def agregar_tarea(tareas, tarea, fecha_limite, prioridad, completada=False):
    nueva_tarea = {"Tarea": tarea, "Fecha límite": fecha_limite, "Prioridad": prioridad, "Completada": completada}
    tareas.append(nueva_tarea)
    print("Tarea agregada exitosamente.")


def mostrar_tareas(tareas):
    if not tareas:
        print("No hay tareas pendientes.")
    else:
        for i, tarea in enumerate(tareas, 1):
            print(f"\nTarea {i}:")
            for clave, valor in tarea.items():
                print(f"{clave}: {valor}")

# Hago la funcion de marcar completada. Las tareas de por defecto estan en False.
# Si solo tengo una tarea y esa ya esta en True. Simplemente printeara que no hay tareas
def marcar_completada(tareas):
    if not tareas:
        print("No hay tareas para marcar.")
        return
    mostrar_tareas(tareas)

    indice = input("Ingrese el número de la tarea a marcar como completada: ")
# Si no es un digito (Numero) nos printeara el siguiente mensaje
    if not indice.isdigit():
        print("Debe ingresar un número.")
        return
# El usuaria vera que aparece "Tarea 1". Este ingresara 1 pero se resta debido a que su posicion es 0
    indice = int(indice) - 1
# Esto verifica cuantas tareas hay. Si hay tres (0, 1, 2). Seran los indices correctos
    if 0 <= indice < len(tareas):
        tareas[indice]["Completada"] = True
        print("Tarea marcada como completada.")
    else:
        print("Índice inválido.")

if __name__ == "__main__":
    lista_tareas = []

    while True:
        print("\n1. Agregar tarea")
        print("2. Mostrar tareas")
        print("3. Marcar como completada")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            tarea_nueva = input("Ingrese la descripción de la tarea: ")
            fecha_limite_nueva = input("Ingrese la fecha límite (formato: dd/mm/yyyy): ")
            prioridad_nueva = input("Ingrese la prioridad: ")
            agregar_tarea(lista_tareas, tarea_nueva, fecha_limite_nueva, prioridad_nueva)

        elif opcion == "2":
            mostrar_tareas(lista_tareas)
# Agrego la opcion para completar tareas
        elif opcion == "3":
            marcar_completada(lista_tareas)

        elif opcion == "4":
            break

        else:
            print("Opción no válida. Intente nuevamente.")