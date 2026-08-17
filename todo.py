tasks=[]
file=open("tasks.txt", "r")
for line in file:
    tasks.append(line.strip())
while True:
    print("=========================")
    print("     WELCOME TO TO-DO LIST")
    print("=========================")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Mark a task as completed")
    print("4. Delete a task")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")
    if choice == "1":
        task = input("Enter the task: ")
        tasks.append(task)
        file=open("tasks.txt", "a")
        file.write(task + "\n")
        file.close()
        print("Task added successfully!")
    elif choice == "2":
        print("Your tasks:")
        if len(tasks) == 0:
            print("No tasks found.")
        else:
            for task in tasks:
                print(task)
    elif choice == "3":
        task = input("Enter the task to mark as completed: ")
        if task in tasks:
            tasks.remove(task)
            file=open("tasks.txt", "w")
            for t in tasks:
                file.write(t + "\n")
            file.close()
            print("Task marked as completed!")
        else:
            print("Task not found.")
    elif choice == "4":

        if len(tasks) == 0:
            print("No tasks to delete.")
        else:
            print("Your Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")
            delete_task = int(input("Enter task number to delete: "))
            tasks.pop(delete_task - 1)
            file = open("tasks.txt", "w")
            for task in tasks:
                file.write(task + "\n")
            file.close()
            print("Task deleted successfully!")
    elif choice == "5":
        print("Thank you for using To-Do List!")
        break           



        

        



    
          

    

