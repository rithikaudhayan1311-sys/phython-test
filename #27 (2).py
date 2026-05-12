#list and tuples
#find largest number in a list.

numbers = [13, 35, 8, 79, 44]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number is:", largest)