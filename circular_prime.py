number = int(input())

n = str(number)

length = len(n)

circular = True

for i in range(length):

    rotate = int(n[i:] + n[:i])

    if rotate < 2:

        circular = False

        break

    for j in range(2, rotate):

        if rotate % j == 0:

            circular = False

            break

    if circular == False:

        break

if circular:

    print("Circular Prime")

else:
    
    print("Not a Circular Prime")