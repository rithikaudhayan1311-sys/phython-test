#34.function to check whether a number is prime.

def prime(num):
    if num % 2 == 0:
        return "Not Prime"
    else:
        return "Prime"

numbers = {
    "A": 6,
    "B": 9
}
for key in numbers:
    print(numbers[key], "-", prime(numbers[key]))