print("To-Do List")
items=[]
def todo():
    try:
        f=open("todos.txt", "r")
        items.extend(f.read().splitlines())
        f.close()
    except FileNotFoundError:
        pass
    while True:
        print("1.Add")
        print("2.View")
        print("3.Exit")
        try:
            num=int(input("Enter your choice: "))
            if num==1:
                item=input("Enter todo item: ")
                items.append(item)
                f=open("todos.txt", "w")
                for i in items:
                    f.write(i + "\n")
                f.close()
                print("Todo added")
            elif num == 2:
                if len(items)==0:
                    print("No todo items there")
                else:
                    for i in items:
                        print(i)
            elif num==3:
                print("Thank you")
                break
            else:
                print("Invalid")
        except ValueError:
            print("Invalid give proper number")

todo()
