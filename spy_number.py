number = int(input())

total = 0

product = 1

while number > 0:

    digit = number % 10

    total += digit 

    product *= digit

    number //= 10

if total == product:

    print("Spy Number")

else:

    print("Not A Spy Number")