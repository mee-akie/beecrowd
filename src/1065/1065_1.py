## FIRST SOLUTION ##

A = int(input())
B = int(input())
C = int(input())
D = int(input())
E = int(input())

evenNumbers = 0

# For each input number, check if it is an even number.
for number in [A, B, C, D, E]:
    if number % 2 == 0:
        evenNumbers += 1

print(f"{evenNumbers} valores pares")


