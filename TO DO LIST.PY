tasks = []

while True:
    print("\n1. Add Task  2. View Tasks  3. Mark Done  4. Delete Task  5. Exit")
    choice = input("Choose: ")
    if choice == '1':
        task = input("Enter task: ")
        tasks.append({"task": task, "done": False})
        print("Task added.")
    elif choice == '2':
        for i, t in enumerate(tasks):
            status = "Done" if t["done"] else "Pending"
            print(f"{i+1}. {t['task']} - {status}")
    elif choice == '3':
        idx = int(input("Task number: ")) - 1
        if 0 <= idx < len(tasks):
            tasks[idx]["done"] = True
            print("Marked done.")
    elif choice == '4':
        idx = int(input("Task number: ")) - 1
        if 0 <= idx < len(tasks):
            tasks.pop(idx)
            print("Deleted.")
    elif choice == '5':
        break