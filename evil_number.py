number = int(input())

binary = bin(number)[2:]

count = binary.count("1")

if count % 2 == 0:

    print("Evil Number")

else:

    print("Not A Evil Number")