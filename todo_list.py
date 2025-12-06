# Simple To-Do List Program

tasks = []  # Empty list to store tasks

def show_menu():
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print("Task added!")

def view_tasks():
    if not tasks:
        print("No tasks found!")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def delete_task():
    view_tasks()
    if tasks:
        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num-1)
            print("Task deleted!")
        else:
            print("Invalid task number!")

def todo_list():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            delete_task()
        elif choice == '4':
            print("Exiting To-Do List...")
            break
        else:
            print("Invalid choice! Try again.")

# Run Program
todo_list()



# 📌 Personal / Daily Tasks

# Wake up at 6 AM

# Drink 2 liters of water

# 30-minute exercise

# Clean my room

# Pay electricity bill

# Call parents

# 📌 Study / College Tasks

# Complete Python assignment

# Study for 1 hour (Maths)

# Attend online class

# Prepare for test

# Read chapter 5

# 📌 Office / Work Tasks

# Send email to client

# Finish project report

# Attend team meeting

# Update website content

# Create presentation slides

# 📌 Shopping / Errands

# Buy milk and bread

# Purchase notebook

# Go to medical shop

# Get bike serviced