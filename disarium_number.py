number = int(input())

original = number

total = 0

digits = str(number)

for i in range(len(digits)):

    digit = int(digits[i])

    total += digit ** (i + 1)

if total == original:

    print("Disarium Number")
    
else:

    print("Not A Disarium Number")