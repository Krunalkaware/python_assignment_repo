def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

def calculate(a, b, operation="add"):
    if operation == "add":
        return add(a, b)
    elif operation == "subtract":
        return subtract(a, b)
    elif operation == "multiply":
        return multiply(a, b)
    elif operation == "divide":
        return divide(a, b)
    else:
        return "Invalid operation"

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", add(num1, num2))

print("Subtraction:", subtract(a=num1, b=num2))
print("Multiplication:", multiply(b=num2, a=num1))
print("Division:", divide(a=num1, b=num2))

print("Default operation result:", calculate(num1, num2))

choice = input("Enter operation (add/subtract/multiply/divide): ").lower()
print("Selected operation result:", calculate(num1, num2, operation=choice))
