# Program to count digits of a number

N = int(input("Enter an integer: "))
count = 0

if N == 0:
    count = 1
else:
    while N > 0:
        count += 1
        N //= 10

print("Count of digits =", count)
