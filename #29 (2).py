#29. find second largest number in a list.

numbers = [20 , 15 , 30 , 35, 40, 48]

largest = second = numbers[0]

for i in numbers:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i

print("Second largest number is:", second)