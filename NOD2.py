#Using string conversion
n = input("Enter number: ")

if n.startswith("-"):
    n = n[1:]

print("Digits =", len(n))