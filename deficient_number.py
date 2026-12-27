number = int(input())

total = 0

for i in range(1, number):

    if number % i == 0:

        total += i

if total < number:

    print("Deficient Number")

else:
    
    print("Not a Deficient Number")