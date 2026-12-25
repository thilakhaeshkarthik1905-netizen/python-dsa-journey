number = int(input())

total = 0

for i in range(1,number):

    if number % i == 0:

        total += i

if total > number:

    print("Abundant Number")

else:

    print("Not A Abundant Number")