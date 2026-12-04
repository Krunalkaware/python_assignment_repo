# Unit 4 - Q4(1): math standard library

import math

number = float(input("Enter a number: "))

if number >= 0:
    print("Square root:", math.sqrt(number))
else:
    print("Square root of a negative number is not a real number.")

whole_number = int(input("Enter a non-negative integer for factorial: "))
if whole_number >= 0:
    print("Factorial:", math.factorial(whole_number))
else:
    print("Factorial is not defined for negative numbers.")

print("Power (number to power 2):", math.pow(number, 2))
print("Ceiling:", math.ceil(number))
print("Floor:", math.floor(number))
