# Program to find sum of even numbers between 1 and A

A = int(input("Enter a positive integer: "))
i = 2   
total = 0

while i <= A:
    total += i
    i += 2

print("Sum of even numbers =", total)
