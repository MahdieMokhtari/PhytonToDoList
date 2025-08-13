taskList = []

def ShowMenu():
    print("-----To Do List-----")
    print("1. New Task")
    print("2. Show Tasks")
    print("3. Delete Task")
    print("4. Exit")

while True:
    ShowMenu()
    choice = input("enter your choice: ")
    
    if choice == "1":
        task = input("Enter New Task: ")
        taskList.append(task.strip())
        
    elif choice == "2":
        if not taskList:
            print("There is no any Task..!")
        else:
            print("------------------------------------")
            for index, item in enumerate(taskList):
                print(f"Task {index + 1} : {item}")
            print("------------------------------------")
    
    elif choice == "3":
        if not taskList:
            print("There is no any Task... Please Choose One..!")
        else:
            for index, item in enumerate(taskList):
                print(f"Task {index + 1} : {item}")
            removeTask = int(input("Enter The Number Of The Task You Wanna Delete: "))
            
            del taskList[removeTask - 1]
            
            for index, item in enumerate(taskList):
                print(f"Task {index + 1} : {item}")
            
    elif choice == "4":
        print("Have a Nice Day, Byeee....")
        break

# Ask any question you have babe
