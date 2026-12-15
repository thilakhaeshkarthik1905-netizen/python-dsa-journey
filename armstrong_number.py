number = int(input())

original = number

total = 0

count = len(str(number))

while number > 0:

    digit = number % 10

    total += digit ** count

    number //= 10

if total == original:

    print("Armstrong Number")

else:
    
    print("Not an Armstrong Number")