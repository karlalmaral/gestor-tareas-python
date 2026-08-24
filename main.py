tareas = []


def mostrar_menu():
    print("\n--- GESTOR DE TAREAS ---")
    print("1. Agregar tarea")
    print("2. Mostrar tareas")
    print("3. Salir")


while True:
    mostrar_menu()
    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        tarea = input("Escribe la nueva tarea: ")
        tareas.append(tarea)
        print("Tarea agregada correctamente.")

    elif opcion == "2":
        if len(tareas) == 0:
            print("No hay tareas registradas.")
        else:
            print("\nLista de tareas:")
            for numero, tarea in enumerate(tareas, start=1):
                print(f"{numero}. {tarea}")

    elif opcion == "3":
        print("Programa finalizado.")
        break

    else:
        print("Opción incorrecta. Intenta nuevamente.")