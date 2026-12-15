number = int(input())

rev = str(number)[::-1]

if number == int(rev):

    print("Palindrome Number")

else:

    print("Not a Palindrome Number")