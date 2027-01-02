number = int(input())

digits = [int(i) for i in str(number)]

sequence = digits.copy()

while True:

    total = sum(sequence[-len(digits):])

    if total == number:

        print("Keith Number")

        break

    if total > number:

        print("Not a Keith Number")
        
        break

    sequence.append(total)