#32. program to find common elements in two lists.

a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7, 8]
list = list(set(a).intersection(b))
print(list)