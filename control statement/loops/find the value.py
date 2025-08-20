# Program to calculate A^B using while loop

A = int(input("Enter base (A): "))
B = int(input("Enter exponent (B): "))

result = 1
i = 1

while i <= B:
    result *= A
    i += 1

print("Result =", result)
