#4. find the largest of three numbers.

a=int(input("enter first number:"))
b=int(input("enter second number:"))
c=int(input("enter third number:"))

if a > b and a > c:
    print("largest number is", a)
elif b > c:
    print("lsrgest number is", b)
else:
    print("larest number is",c)    