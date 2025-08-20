# Program to find sum of odd numbers between 1 and A

A = int(input("Enter a positive integer: "))
i = 1   
total = 0

while i <= A:
    total += i
    i += 2

print("Sum of odd numbers =", total)
