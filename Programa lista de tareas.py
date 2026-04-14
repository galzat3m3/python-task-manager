def mostrar_menu():
    print("\n--- GESTOR DE TAREAS ---")
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Buscar tarea")
    print("4. Eliminar tarea")
    print("5. Salir")


def agregar_tarea(tareas):
    tarea = input("Ingresa la descripcion de la tarea: ")
    tareas.append(tarea)
    guarda_tareas(tareas)
    print("Tarea agregada exitosamente.")


def ver_tareas(tareas):
    if len(tareas) == 0:
        print("No hay tareas registradas.")
    else:
        print("\n--- LISTA DE TAREAS ---")
        for i, tarea in enumerate(tareas, start=1):
            print(f"{i}. {tarea}")
def buscar_tarea(tareas):
    palabra = input("ingresa la palabra clave para buscar: ").lower()
    encontrada = False
    for i, tarea in enumerate(tareas, start=1):
        if palabra in tarea.lower():
            print(f"{i}. {tarea}")
            encontrada = True
        if not encontrada:
            print("No se encontraron tareas con esa palabra clave.")    
def eliminar_tarea(tareas):
    if len(tareas) == 0:
        print("No hay tareas para eliminar.")
        return
    ver_tareas(tareas)
    numero = int(input("Ingresa el numero de la tarea que deseas eliminar: "))
    if numero >= 1 and numero <= len(tareas):
        tarea_eliminada = tareas.pop(numero - 1)
        guarda_tareas(tareas)
        print(f"Tarea eliminada: {tarea_eliminada}")
    else:
        print("Numero de tarea no valido.")
def guarda_tareas(tareas):
    import os
    ruta_archivo = os.path.join(os.path.dirname(__file__), "tareas.txt")
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
              for tarea in tareas:
                archivo.write(tarea + "\n")
def cargar_tareas(): 
    import os
    ruta_archivo = os.path.join(os.path.dirname(__file__), "tareas.txt")
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            return [line.strip() for line in archivo]
    except FileNotFoundError:
        return []

def main():
    tareas = cargar_tareas()
    opcion = ""

    while opcion != "5":
        mostrar_menu()
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            agregar_tarea(tareas)
        elif opcion == "2":
            ver_tareas(tareas)
        elif opcion == "3":
            buscar_tarea(tareas)
        elif opcion == "4":
            eliminar_tarea(tareas)
            print("Eliminando tarea...")    
        elif opcion == "5":
            print("Saliendo del programa...")

        
        else:
            print("Opcion no valida, por favor elige una opcion del menu.")


main()