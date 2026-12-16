number = int(input())

square = number * number

if str(square).endswith(str(number)):

    print("Automorphic Number")

else:
    
    print("Not Automorphic Number")