#24. convert lowercase to uppercase without using inbuilt function.

string = input("Enter a lowercase string: ")

result = ""

for ch in string:

    if ch >= 'a' and ch <= 'z':
        result += chr(ord(ch) - 32)
    else:
        result += ch

print("Uppercase String =", result)