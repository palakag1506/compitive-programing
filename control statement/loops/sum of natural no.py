# Program to find sum of natural numbers from 1 to N

N = int(input("Enter a positive integer: "))
i = 1
total = 0

while i <= N:
    total += i
    i += 1

print("Sum =", total)
