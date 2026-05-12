#15. print Fibonacci series up to N terms.

n = int(input("enter a number of terms:"))

a=0
b=1

for i in range(n):
    print(a)
    c= a+ b 
    a=b
    b=c
    