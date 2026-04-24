from datetime import datetime
import json


def choices_list():
    print("\n[1] Add task")
    print("[2] Show tasks")
    print("[3] Mark as done")
    print("[4] Delete task")
    print("[5] Edit task")
    print("[6] Filter tasks by status")
    print("[7] EXIT")


def save_tasks(tasks):
    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)


def load_tasks():
    try:
        with open("tasks.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def show_tasks(tasks):
    if not tasks:
        print("No tasks yet")
    else:
        for task in tasks:
            print(f"ID: {task['id']}")
            print(f"Title: {task['title']}")
            print(f"Description: {task['description']}")
            print(f"Status: {task['status']}")
            print(f"Created at: {task['createdAt']}")
            print("-" * 30)


tasks = load_tasks()

if tasks:
    next_id = max(task["id"] for task in tasks) + 1
else:
    next_id = 1


while True:
    choices_list()

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid choice")
        continue

    if choice == 7:
        print("Goodbye!")
        break

    elif choice == 1:
        print("Add task selected")

        task_title = input("Insert task title: ")
        task_description = input("Insert task description: ")

        new_task = {
            "id": next_id,
            "title": task_title,
            "description": task_description,
            "status": "todo",
            "createdAt": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        tasks.append(new_task)
        next_id += 1
        save_tasks(tasks)

        print("Task added")

    elif choice == 2:
        print("Tasks:")
        show_tasks(tasks)

    elif choice == 3:
        print("Mark as done selected")

        if not tasks:
            print("No tasks yet")
        else:
            show_tasks(tasks)

            try:
                task_id = int(input("Enter task ID: "))
            except ValueError:
                print("Invalid task ID")
                continue

            selected_task = None

            for task in tasks:
                if task["id"] == task_id:
                    selected_task = task

            if selected_task is None:
                print("Task not found")
            else:
                if selected_task["status"] != "done":
                    selected_task["status"] = "done"
                    save_tasks(tasks)
                    print(f"Task {selected_task['id']} marked as done")
                else:
                    print("This task is already done")

    elif choice == 4:
        print("Delete task selected")

        if not tasks:
            print("No tasks yet")
        else:
            show_tasks(tasks)

            try:
                task_id = int(input("Enter task ID: "))
            except ValueError:
                print("Invalid task ID")
                continue

            selected_task = None

            for task in tasks:
                if task["id"] == task_id:
                    selected_task = task

            if selected_task is None:
                print("Task not found")
            else:
                tasks.remove(selected_task)
                save_tasks(tasks)
                print(f"{selected_task['title']} deleted")

    elif choice == 5:
        print("Edit task selected")

        if not tasks:
            print("No tasks yet")
        else:
            show_tasks(tasks)

            try:
                task_id = int(input("Enter task ID to edit: "))
            except ValueError:
                print("Invalid task ID")
                continue

            selected_task = None

            for task in tasks:
                if task["id"] == task_id:
                    selected_task = task

            if selected_task is None:
                print("Task not found")
            else:
                print("\nWhat do you want to edit?")
                print("[1] Title")
                print("[2] Description")
                print("[3] Status")

                try:
                    edit_choice = int(input("Choose option: "))
                except ValueError:
                    print("Invalid option")
                    continue

                if edit_choice == 1:
                    new_title = input("Enter new title: ")
                    selected_task["title"] = new_title
                    save_tasks(tasks)
                    print("Title updated")

                elif edit_choice == 2:
                    new_description = input("Enter new description: ")
                    selected_task["description"] = new_description
                    save_tasks(tasks)
                    print("Description updated")

                elif edit_choice == 3:
                    print("[1] todo")
                    print("[2] in_progress")
                    print("[3] done")

                    try:
                        status_choice = int(input("Choose new status: "))
                    except ValueError:
                        print("Invalid status")
                        continue

                    if status_choice == 1:
                        selected_task["status"] = "todo"
                        save_tasks(tasks)
                        print("Status updated")

                    elif status_choice == 2:
                        selected_task["status"] = "in_progress"
                        save_tasks(tasks)
                        print("Status updated")

                    elif status_choice == 3:
                        selected_task["status"] = "done"
                        save_tasks(tasks)
                        print("Status updated")

                    else:
                        print("Invalid status")

                else:
                    print("Invalid edit option")

    elif choice == 6:
        print("Filter tasks by status")

        print("[1] todo")
        print("[2] in_progress")
        print("[3] done")

        try:
            status_choice = int(input("Choose status: "))
        except ValueError:
            print("Invalid status")
            continue

        if status_choice == 1:
            selected_status = "todo"
        elif status_choice == 2:
            selected_status = "in_progress"
        elif status_choice == 3:
            selected_status = "done"
        else:
            print("Invalid status")
            continue

        filtered_tasks = []

        for task in tasks:
            if task["status"] == selected_status:
                filtered_tasks.append(task)

        if not filtered_tasks:
            print("No tasks with this status")
        else:
            show_tasks(filtered_tasks)

    else:
        print("Invalid choice")