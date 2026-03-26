#DAY -2

import  string
import  random

length = int(input("Enter the length of the password :"))

char = string.ascii_letters + string.digits + string.punctuation

password = "".join(random.choice(char) for i in range(length))

print("Generated password :", password)