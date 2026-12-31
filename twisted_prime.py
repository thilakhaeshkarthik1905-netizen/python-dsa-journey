number = int(input())

prime = True

if number < 2:

    prime = False

for i in range(2, number):

    if number % i == 0:

        prime = False

        break

reverse = int(str(number)[::-1])

if reverse < 2:

    prime = False

for i in range(2, reverse):

    if reverse % i == 0:

        prime = False

        break

if prime:

    print("Twisted Prime Number")

else:
    
    print("Not a Twisted Prime Number")