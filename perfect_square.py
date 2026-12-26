number = int(input())

for i in range(1,number + 1):

    if i * i == number:

        print("Perfect Number")

        break

else:

    print("Not A Perfect Number")