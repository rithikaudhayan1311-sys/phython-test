#25.remove spaces from a string.

string = input("Enter a string: ")

result = ""

for ch in string:
    if ch != " ":
        result += ch

print("remove spaces from string:", result)