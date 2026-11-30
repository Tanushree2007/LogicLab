#Using logarithm
import math

n = int(input("Enter number: "))
n = abs(n)

if n == 0:
    count = 1
else:
    count = int(math.log10(n)) + 1

print("Digits =", count)