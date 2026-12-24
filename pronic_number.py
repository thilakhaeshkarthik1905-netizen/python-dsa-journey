number = int(input())

found = False

for i in range(number + 1):

    if i * (i + 1) == number:

        found = True

        break

if found:

    print("Pronic Number")

else:
    
    print("Not a Pronic Number")