import os

TASK_FILE = "tasks.txt"

def load_task():
    tasks = []
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r", encoding = "utf-8") as f:
            for line in f:
                text, status = line.strip().rsplit("||",1)
                tasks.append({"text": text , "done": status == "done"})
    return tasks

def display_task(tasks):
    if tasks: # task is a list of dictionary
        print("Displaying tasks....\n")
        for i, task in enumerate(tasks, 1):
            checkbox = "✅" if task["done"] else " "
            print(f"{i} : [{checkbox}] {task['text']}")
        print()
    else:
        print("No task found ")

def save_task(tasks):
    with open(TASK_FILE , "w" , encoding = "utf-8") as f:
        for task in tasks:
            status = "Done" if task["done"] else "Not Done"
            f.write(f"{task['text']}||{status}\n")

def task_manager():
    tasks= load_task()
    while True:

        print("\nChoices : ")
        print("1. Add Task") 
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")
        try:
            choice = input("Please enter your choice(1-5): ").strip()
            if choice == "1":
                task = input("Enter new task : ").strip()
                tasks.append({"text": task, "done" : False})
                save_task(tasks)

            elif choice == "2":
                display_task(tasks)

            elif choice == "3":
                display_task(tasks)
                num = int(input("Enter which task needs to be marked completed : ").strip())
                if  1 <= num <= len(tasks):
                    tasks[num-1]["done"] = True
                    save_task(tasks)
                    print("task marked completed successfully")
                else:
                    print("Enter a valid task number ")
            elif choice == "4":
                display_task(tasks)
                
                num = int(input("Enter which task needs to be deleted : ").strip())
                if  1 <= num <= len(tasks):
                    removed = tasks.pop(num-1)
                    save_task(tasks)
                    print(f"task successfully deleted: {removed}")

                else:
                    print("Enter a valid task number ")
            elif choice == "5":
                print("Exiting the task manager....")
                break
        except:
            print("Please enter a valid number between 1 to 5 ")
task_manager()

    



