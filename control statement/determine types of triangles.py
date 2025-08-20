a =int(input("Enter a angle: "))
b=int(input("Enter b angle: "))
c=int(input("Enter c angle: "))

if a + b + c == 180:  
    if 90 in (a, b, c):
        print("Right Triangle")
    elif(x > 90 for x in (a, b, c)):
        print("Obtuse Triangle")
    else:
        print("Acute Triangle")
else:
    print("Not a valid triangle")
