#39. generate random password.

import random
import string

length = 8

characters = string.ascii_letters + string.digits

password = ""

for i in range(length):
    password = password + random.choice(characters)

print("Password:", password)