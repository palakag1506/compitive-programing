def count_digit_occurrences(num,b):
    count = 0
    while num!=0:
        value = num% 10
        if value == b:
            count+=1
        num=num//10
    print(count)
num = int(input())
b = int(input())
count_digit_occurrences(num,b)