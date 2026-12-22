number = int(input())

seen = set()

while number != 1 and number not in seen:

    seen.add(number)

    total = 0

    while number > 0:

        digit = number % 10

        total += digit ** 2

        number //= 10

    number = total

if number == 1:

    print("Happy Number")

else:
    
    print("Not a Happy Number")