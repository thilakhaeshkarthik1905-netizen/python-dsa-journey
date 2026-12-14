number = int(input())

original = number

sum = 0

for i in range(1,number):

    if  number % i == 0:

        sum += i

if sum == original:

    print("Perfect Number")

else:

    print("Not A Perfect Number")