# check if last digit is 5 and divisible by 7
value = int(input("Enter the number: "))

if value % 7 == 0 and value % 10 == 5:
    print("Yes, it is divisible by 7 and last digit is 5")
else:
    print("No!! It is not divisible by 7 and last digit is not 5")
