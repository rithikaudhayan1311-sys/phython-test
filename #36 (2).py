#36.calculate sum of elements in a list.

def list_sum(numbers):
    total = 0

    for i in numbers:
        total = total + i

    return total

nums = [10, 20, 30, 40,50]

print("Sum is:", list_sum(nums))