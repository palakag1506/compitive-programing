user1 = int(input("Enter the first number: "))
user2 = int(input("Enter the second number: "))
user3 = int(input("Enter the third number: "))

if user1 > user2 and user1 > user3:
    print("User1 number is maximum")
elif user2 > user1 and user2 > user3:
    print("User2 number is maximum")
else:
    print("User3 number is maximum")
