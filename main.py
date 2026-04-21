try:
    with open("tasks.txt", "r") as f:
        todolist = [line.strip() for line in f]
except FileNotFoundError:
    todolist=[]

def save_tasks(tasks):
    with open("tasks.txt","w") as f:
        for task in tasks:
            f.write(task + "\n")



while True:
    
    command = input('Enter a command(add,show,delete,exit): ')
    match command.strip().lower():
        case 'show':
            if todolist:
                for i, item in enumerate(todolist,1):
                    print(f'{i}) {item}')
            else:
                print('There is no elements in your to do list')
        case 'exit':
            break
        case 'delete':
            
            try:
                delpos = int(input('Enter which position you want to delete: '))
                if 1<=delpos<= len(todolist):
                    print(f'Task {todolist[delpos-1]} deleted')
                    del todolist[delpos-1]
                    save_tasks(todolist)
                    
                else:
                    print(f'There is no number {delpos} position in the list')
            except ValueError:
                print("Enter a valid number")
                continue
                
        case 'add':
            addel = input('Type an element to add to the list:').strip()
            if not addel:
                print("Task can't be empty")
            else:
                todolist.append(addel.capitalize())
                save_tasks(todolist)
                print(f'Task {addel} added')
        case _:
            print('There is no such func')
