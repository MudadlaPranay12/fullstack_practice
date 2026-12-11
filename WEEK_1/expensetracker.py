print("Expense Tracker")
expenses = []
def expense():
    while True:
        print("1.Add")
        print("2.View")
        print("3.Total")
        print("4.Exit")
        try:
            num=int(input("Enter your choice: "))
            if num==1:
                description=input("Enter desc: ")
                amount=float(input("Enter amt: "))
                if amount > 0:
                    expenses.append((description, amount))
                    print("Expense added successfully")
                else:
                    print("Enter +ve amt")
            elif num==2:
                if len(expenses) == 0:
                    print("No expenses present here")
                else:
                    for i in expenses:
                        print(i[0], i[1])
            elif num==3:
                total=0
                for i in expenses:
                    total=total+i[1]
                print("Total expenses: $", total)
            elif num==4:
                print("Thank you")
                break
            else:
                print("Invalid choice")
        except ValueError:
            print("Invalid input. Enter a valid number.")
expense()
