number = int(input())

original = number

total = 0

square = number ** 2

while square > 0:

    digit = square % 10

    total += digit

    square //= 10

if total == original:

    print("Neon Number")

else:

    print("Not a Neon Number")