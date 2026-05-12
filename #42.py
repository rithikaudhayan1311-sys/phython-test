#43. program to implement binary search.

numbers = [10, 20, 30, 40, 50]

search = int(input("Enter number: "))
low = 0
high = len(numbers) - 1
found = False

while low <= high:
    mid = (low + high) // 2

    if numbers[mid] == search:
        found = True
        break

    elif numbers[mid] < search:
        low = mid + 1

    else:
        high = mid - 1
if found:
    print("Element Found")
else:
    print("Element Not Found")