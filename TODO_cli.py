# Simple CLI To-Do List using Python

def display(): 
    if not TO_DO:
        print("No tasks available")
        return
    i=1
    for key, value in TO_DO.items():
        print(f"{i}. {key} - {value}")
        i +=1

def remove(pop_item):
    if pop_item in TO_DO:
        TO_DO.pop(pop_item)
    else:
        print("Task not found")
def alter(alter_item, new_value):
    if alter_item in TO_DO:
        TO_DO[alter_item] = new_value
    else:
        print("Task not found")    

def add(add_key,add_value):
    if add_key in TO_DO:
        print("Task already exists")
    else:
        TO_DO[add_key] = add_value    

TO_DO = {}
while True:
    key = input("enter Tasks: ")
    if key == 'q':
        break
    value = input("enter the status(pending,completed): ")
    TO_DO[key] = value
while(True):
    choose = input("what do you want(display, remove, alter, add, exit): ")
    if choose == "display":
        display()
    elif choose == "remove":
        pop_item = input("which task to remove: ")
        remove(pop_item)
    elif choose == "alter":
        alter_item = input("which task to alter: ")
        new_value = input("status after afteration: ")
        alter(alter_item, new_value)
    elif choose == "add":
        add_key = input("Enter task to add: ")
        add_value = input("value to add: ")
        add(add_key,add_value)
    elif choose == "exit":
        break
        
    else:
        print("invalid choose")
