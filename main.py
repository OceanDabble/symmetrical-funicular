def add(a, b):
    print(a+b)

def sub(a,b):
    print(a-b)

def div(a,b):
    print(a/b)

def mul(a,b):
    print(a*b)

a = int(input("Enter a number "))
b = int(input("Enter second number "))
oper = input("Enter an operator ")

if oper == "/":
    div(a,b)
elif oper == "*":
    mul(a,b)
elif oper =="+":
    add(a,b)
elif oper == "-":
    sub(a,b)
else:
    print("Enter a valid operator")
