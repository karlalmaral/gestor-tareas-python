tareas = []


def mostrar_menu():
    print("\n--- GESTOR DE TAREAS ---")
    print("1. Agregar tarea")
    print("2. Mostrar tareas")
    print("3. Eliminar tarea")
    print("4. Salir")


def mostrar_tareas():
    if len(tareas) == 0:
        print("No hay tareas registradas.")
    else:
        print("\nLista de tareas:")
        for numero, tarea in enumerate(tareas, start=1):
            print(f"{numero}. {tarea}")


while True:
    mostrar_menu()
    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        tarea = input("Escribe la nueva tarea: ").strip()

        if tarea:
            tareas.append(tarea)
            print("Tarea agregada correctamente.")
        else:
            print("La tarea no puede estar vacía.")

    elif opcion == "2":
        mostrar_tareas()

    elif opcion == "3":
        if len(tareas) == 0:
            print("No hay tareas para eliminar.")
        else:
            mostrar_tareas()

            try:
                numero = int(input("Número de tarea a eliminar: "))

                if 1 <= numero <= len(tareas):
                    eliminada = tareas.pop(numero - 1)
                    print(f"Tarea eliminada: {eliminada}")
                else:
                    print("Número de tarea incorrecto.")

            except ValueError:
                print("Debes escribir un número.")

    elif opcion == "4":
        print("Programa finalizado.")
        break

    else:
        print("Opción incorrecta. Intenta nuevamente.")