class calculator:
    def add(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b
    def mul(self,a,b):
        return a*b
    def div(self,a,b):
        try:
            return a/b
        except ZeroDivisionError:
            print("Cant divide by zero")
c=calculator()
while True:
    print("1.Add")
    print("2.Sub")
    print("3.Mul")
    print("4.Div")
    print("5.Exit")
    num=int(input("Enter your choice: "))
    if num==1:
        a=float(input("Enter 1st no: "))
        b=float(input("Enter 2nd no: "))
        print("Result:",c.add(a,b))
    elif num==2:
        a=float(input("Enter 1st no: "))
        b=float(input("Enter 2nd no: "))
        print("Result:",c.sub(a,b))
    elif num==3:
        a=float(input("Enter 1st no: "))
        b=float(input("Enter 2nd no: "))
        print("Result:",c.mul(a,b))
    elif num==4:
        a=float(input("Enter 1st no: "))
        b=float(input("Enter 2nd no: "))
        print("Result:",c.div(a,b))
    elif num==5:
        print("Thank you")
        break
    else:
        print("Invalid choice") 
