number = int(input())

original = number

total = 0

while number > 0:

    digit = number % 10

    pro = 1

    for i in range(1,digit + 1):

        pro *= i

    total += pro

    number //= 10

if total == original:

    print("Strong Number")

else:
    print("Not Strong Number")