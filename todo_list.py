# List to store all the tasks
tasks = []

# Function to add a new task
def add_task():
    task = input("Enter a new task: ")
    tasks.append({"task": task, "done": False})
    print(f"'{task}' has been added to your list!\n")

# Function to show all tasks
def show_tasks():
    if len(tasks) == 0:
        print("You have no tasks yet.\n")
    else:
        print("\n Your To-Do List:")
        for i, task in enumerate(tasks, start=1):
            status = "Done" if task["done"] else "Not Done"
            print(f"{i}. {task['task']} - {status}")
        print()  # blank line for spacing

# Function to mark a task as completed
def mark_task_done():
    show_tasks()
    if len(tasks) == 0:
        return  # no tasks to mark

    try:
        number = int(input("Enter the task number to mark as done: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["done"] = True
            print(f"'{tasks[number - 1]['task']}' marked as done!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Function to delete a task
def delete_task():
    show_tasks()
    if len(tasks) == 0:
        return  # no tasks to delete

    try:
        number = int(input("Enter the task number to delete: "))
        if 1 <= number <= len(tasks):
            removed_task = tasks.pop(number - 1)
            print(f"'{removed_task['task']}' deleted successfully!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Main program loop
def main():
    while True:
        print("========== TO-DO MENU ==========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")
        print("===============================\n")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_task()
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            mark_task_done()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye! Thanks for using the To-Do List App.")
            break
        else:
            print("Please enter a number between 1 and 5.\n")

# Run the program
if __name__ == "__main__":
    main()
