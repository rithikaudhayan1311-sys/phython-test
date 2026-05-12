#22. check whether a string is palindrome.

string = input("Enter a string: ")

reverse = string[::-1]

if string == reverse:
    print("Palindrome")
else:
    print("Not Palindrome") 