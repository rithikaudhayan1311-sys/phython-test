#40. simple calculator using functions.

a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
c=input("enter the operator you want to use:")

if c=="+":
    print(a+b)
elif c=="-":
    print(a-b)
elif c=="*":
    print(a*b)
elif c=="/":
    print(a/b)
else:
    print("cannot divide by zero")    
    
                
