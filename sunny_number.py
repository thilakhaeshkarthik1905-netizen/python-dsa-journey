import math

number = int(input())

value = number + 1

root = math.isqrt(value)

if root * root == value:
    print("Sunny Number")
else:
    print("Not a Sunny Number")