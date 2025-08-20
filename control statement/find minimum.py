A = int( input("Enter three numbers: "))
B = int (input("Enter three numbers: "))
C = int( input("Enter three numbers: "))


if A <= B and A <= C:
    print("Minimum =", A)
elif B <= A and B <= C:
    print("Minimum =", B)
else:
    print("Minimum =", C)
