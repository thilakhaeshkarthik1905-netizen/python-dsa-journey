number = int(input())

original = number

total = 0

while number > 0:

    digit = number % 10

    total += digit

    number //= 10

if total != 0 and original % total == 0:

    print("Harshad Number")

else:

    print("Not A Harshad Number")