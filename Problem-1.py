class calculator:
    def add(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b
    def multi(self,a,b):
        return a*b
    def div(self,a,b):
        return a/b

cal=calculator()
a=float(input("Enter a:"))
b=float(input("Enter b:"))
operation=input("Enter a operation:".lower())

if operation=="add":
    print(cal.add(a,b))
elif operation=="sub":
    print(cal.sub(a,b))
elif operation=="Mul":
    print(cal.multi(a,b))
else:
    print(cal.div(a,b))
