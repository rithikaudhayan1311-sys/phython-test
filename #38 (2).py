#38.  find the key with maximum value in dictionary.

students = {
    "Ravi": 85,
    "Priya": 95,
    "Arun": 78
}

max_key = max(students, key=students.get)

print("Highest mark scored by:", max_key)
