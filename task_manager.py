import json
import os
DATA_FILE = "tasks.json"
def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)
def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)
def add_task(descripcion):
    tasks = load_tasks()
    tasks.append({"descripcion": descripcion, "completado": False})
    save_tasks(tasks)
    print("tarea agregada correctamente")
def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("no hay tareas registradas")
        return
    for i, task in enumerate(tasks):
        status = "bien" if task["completado"] else "PEND"
        print(f"{i+1}. [{status}] {task['descripcion']}")
def complete_task(index):
    tasks = load_tasks()
    if index < 1 or index > len(tasks):
        print("indice no valido")
        return
    tasks[index-1]["completado"] = True
    save_tasks(tasks)
    print("tarea completada")

def delete_task(index):
    tasks = load_tasks()
    if index < 1 or index > len(tasks):
        print("indice no valido")
        return
    tasks.pop(index-1)
    save_tasks(tasks)
    print("tarea eliminada")
if __name__ == "__main__":
    while True:
        print("1. agregar tarea")
        print("2. listar tareas")
        print("3. completar tarea")
        print("4. eliminar tarea")
        print("5. salir")
        option = input("Seleccione opcion: ")
        if option == "1":
            desc = input("descripcion de la tarea: ")
            add_task(desc)
        elif option == "2":
            list_tasks()
        elif option == "3":
            idx = int(input("numero de tarea a completar: "))
            complete_task(idx)
        elif option == "4":
            idx = int(input("numero de tarea a eliminar: "))
            delete_task(idx)
        elif option == "5":
            print("saliendo")
            break
        else:
            print("opcion no valida")
