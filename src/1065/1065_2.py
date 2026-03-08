## SECOND SOLUTION ##

# A method that returns True if a number is even
# and False if not.
def isAnEvenNumber(number):
    if number % 2 == 0:
        return True
    else:
        return False

A = int(input())
B = int(input())
C = int(input())
D = int(input())
E = int(input())

evenNumbers = 0

for number in [A, B, C, D, E]:
    # Check if it is an even number.
    if isAnEvenNumber(number):
        evenNumbers += 1

print(f"{evenNumbers} valores pares")