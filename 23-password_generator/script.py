# https://youtu.be/oDOw5tB3Udw?si=DWrDB59rRT2s5lGR&t=26662

#!/usr/bin/env python3

import random


def generatePassword(passwordLength):
    password = ""
    characterSet = "qwertyuiopasdfghjklzxcvbnm1234567890_-"
    for i in range(1, passwordLength + 1):
        password = password + random.choice(characterSet)
        # print(password, len(password))
    return password


passwordLength = int(input("Enter the length of password > "))


if passwordLength < 8:
    print("Your password must be minimum 8 characters long")
    exit()


password = generatePassword(passwordLength)
print(password)
