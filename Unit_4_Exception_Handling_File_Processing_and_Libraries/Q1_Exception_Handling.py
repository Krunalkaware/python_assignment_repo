# Unit 4 - Q1: Exception Handling

# Handle invalid numerical input and division by zero.
try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    result = a / b
except ValueError:
    print("Please enter valid numbers.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print("Division result:", result)
finally:
    print("Division program finished.")

# Handle invalid list index.
numbers = [10, 20, 30]
try:
    index = int(input("\nEnter list index (0 to 2): "))
    print("Selected value:", numbers[index])
except ValueError:
    print("Index must be a number.")
except IndexError:
    print("That list index does not exist.")

# Use raise when age is below 18.
try:
    age = int(input("\nEnter your age: "))
    if age < 18:
        raise ValueError("Age must be 18 or above.")
except ValueError as error:
    print("Age error:", error)
else:
    print("Age accepted.")
finally:
    print("Age check finished.")
