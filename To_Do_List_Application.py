# To-Do List Application

tasks = []

def show_tasks():
    if not tasks:
        print("No tasks found!")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

while True:
    print("\n--- To-Do List Menu ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter a task: ")
        tasks.append(task)
        print("Task added successfully!")
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        print("Exiting To-Do List. Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")