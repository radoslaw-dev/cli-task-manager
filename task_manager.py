def choices_list():
    print(f"[1] Add task")
    print(f"[2] Show tasks")
    print(f"[3] Mark as done")
    print(f"[4] Delete task")
    print(f"[5] EXIT")

tasks = []



while True:
    choices_list()
    choice = int(input("Enter your choice: "))
    if choice == 5:
        break
    elif choice == 1:
        print("Add task selected")
        task_title = input("Insert task: ")
        new_task = {"title": task_title, "done": False}
        tasks.append(new_task)
        print("Task added")
    elif choice == 2:
        print("Tasks: ")
        if not tasks:
            print("No tasks yet")
        else:
            for number, task in enumerate(tasks):
                if task["done"]:
                    symbol = "[✓]"

                else:
                    symbol = "[ ]"

                print(f"{number + 1}. {symbol} {task['title']}")

    elif choice == 3:
        print("Mark as done selected")
        if not tasks:
            print("No tasks yet")
        else:
                for number, task in enumerate(tasks):
                    if task["done"]:
                        symbol = "[✓]"

                    else:
                        symbol = "[ ]"

                    print(f"{number + 1}. {symbol} {task['title']}")

                number_choice = int(input("Enter task number: "))
                index = number_choice - 1
                if index >= 0 and index < len(tasks):
                    if not tasks[index]["done"]:
                        tasks[index]["done"] = True
                        print(f"Task {index + 1} marked as done")
                    else:
                        print("This task is already done")
                else:
                    print("Invalid task number")
    elif choice == 4:
        print("Delete task selected")
        if not tasks:
            print("No tasks yet")
        else:
            for number, task in enumerate(tasks):
                if task["done"]:
                    symbol = "[✓]"

                else:
                    symbol = "[ ]"

            print(f"{number + 1}. {symbol} {task['title']}")
            number_choice = int(input("Enter task number: "))
            index = number_choice - 1
            if index >= 0 and index < len(tasks):
                selected_task = tasks[index]
                del tasks[index]
                print(f" {selected_task["title"]} deleted")
            else:
                print("Invalid task number")

    else:
        print("Invalid choice")