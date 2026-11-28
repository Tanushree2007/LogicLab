#Using for loop with string
n = input("Enter number: ")
total = 0

for digit in n:
    total += int(digit)

print(total)