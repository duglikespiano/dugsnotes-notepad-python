for ch in "가D 1":
    print(repr(ch), len(ch.encode("utf-8")), ch.encode("utf-8").hex(" "))

for ch in "박더그":
    print(repr(ch), len(ch.encode("utf-8")), ch.encode("utf-8").hex(" "))

for ch in "Dug Park":
    print(repr(ch), len(ch.encode("utf-8")), ch.encode("utf-8").hex(" "))


########################################################################
n = 172

print(bin(n))  # 0b10101100
print(hex(n))  # 0xac

print(int("10101100", 2))  # 172
print(int("AC", 16))  # 172


########################################################################


a = 12  # 00001100
b = 10  # 00001010

print(a & b)  # AND
print(a | b)  # OR
print(a ^ b)  # XOR

########################################################################

import random

n = random.randint(0, 255)
print("binary:", format(n, "08b"))
input("Write it in hex and decimal, then press Enter...")
print("hex:", format(n, "02x"), "| decimal:", n)
