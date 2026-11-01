import json
from pathlib import Path

FILE_NAME = "tasks.json"

def load_tasks():
    if Path(FILE_NAME).exists():
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []

def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)

tasks = load_tasks()

while True:
    print("\n1. Add task")
    print("2. Show tasks")
    print("3. Delete task")
    print("4. Mark task as done")
    print("5. Exit")

    choice = input("Choose: ")

    match choice:
        case "1":
            name = input("Task name: ")
            tasks.append({"name": name, "done": False})
            save_tasks(tasks)
            print("Task added.")

        case "2":
            if not tasks:
                print("There are no tasks.")
            else:
                for number, task in enumerate(tasks, start=1):
                    status = "Done" if task["done"] else "Not done"
                    print(f"{number}. {task['name']} - {status}")

        case "3":
            if not tasks:
                print("There are no tasks to delete.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task['name']}")
                try:
                    number = int(input("Task number: "))
                    if 1 <= number <= len(tasks):
                        tasks.pop(number - 1)
                        save_tasks(tasks)
                        print("Task deleted.")
                    else:
                        print("Invalid number.")
                except ValueError:
                    print("Please enter a number.")

        case "4":
            if not tasks:
                print("There are no tasks.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task['name']}")
                try:
                    number = int(input("Task number: "))
                    if 1 <= number <= len(tasks):
                        tasks[number - 1]["done"] = True
                        save_tasks(tasks)
                        print("Task marked as done.")
                    else:
                        print("Invalid number.")
                except ValueError:
                    print("Please enter a number.")

        case "5":
            print("Goodbye.")
            break

        case _:
            print("Invalid choice.")
