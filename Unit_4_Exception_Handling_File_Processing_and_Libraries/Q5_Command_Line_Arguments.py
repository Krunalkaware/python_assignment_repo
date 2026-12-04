# Unit 4 - Q5: Command-Line Arguments
# Example:
# python Q5_Command_Line_Arguments.py 10 5 +
# Put * in quotes in PowerShell if needed: "*"

import sys


if len(sys.argv) != 4:
    print("Usage: python Q5_Command_Line_Arguments.py number1 number2 operator")
    print('Example: python Q5_Command_Line_Arguments.py 10 5 "+"')
else:
    try:
        a = float(sys.argv[1])
        b = float(sys.argv[2])
        operator = sys.argv[3]

        if operator == "+":
            result = a + b
        elif operator == "-":
            result = a - b
        elif operator == "*":
            result = a * b
        elif operator == "/":
            if b == 0:
                result = "Cannot divide by zero"
            else:
                result = a / b
        else:
            result = "Invalid operator. Use +, -, * or /."

        print("Result:", result)

    except ValueError:
        print("Please provide valid numbers.")
