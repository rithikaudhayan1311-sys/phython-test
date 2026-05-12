#20. print numbers from 1 to 100 that are divisible by 3 and 5.

for num in range(1, 101):
    
    if num % 3 == 0 and num % 5 == 0:
        print(num)
        