def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def multi(a,b):
    return a*b

def divide(a,b):
    return a/b


a=int(input(" Enter the first number  "))
b=int(input("Enter your second number  "))
opreator=input("What opreator do u want   ")


if opreator=="+":
    print(add(a,b))
elif opreator=="-":
    print(sub(a,b))
elif opreator=="*":
    print(multi(a,b))
else:
    print(divide(a,b))
