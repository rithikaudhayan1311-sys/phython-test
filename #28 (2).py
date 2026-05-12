#28. remove duplicates from a list.

mylist = [1 , 2 , 2 , 3 ,4 ,5 ]
mylist = list(dict.fromkeys(mylist))
print(mylist)
