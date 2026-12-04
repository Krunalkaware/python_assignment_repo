# Unit 3 - Q3: List Operations and List Comprehension

n = int(input("How many numbers do you want to enter? "))
numbers = []

for i in range(n):
    value = int(input(f"Enter number {i + 1}: "))
    numbers.append(value)

print("Original list:", numbers)

# Insert an element at a specified index.
position = int(input("Enter index where you want to insert a number: "))
value = int(input("Enter number to insert: "))
numbers.insert(position, value)
print("After insert:", numbers)

# Remove an element by value if it exists.
value = int(input("Enter a number to remove: "))
if value in numbers:
    numbers.remove(value)
else:
    print("Number not found.")
print("After remove:", numbers)

# pop() removes an element by index. Use the last element if list is not empty.
if numbers:
    removed = numbers.pop()
    print("Popped value:", removed)

print("Ascending order:")
numbers.sort()
print(numbers)

print("Descending order:")
numbers.sort(reverse=True)
print(numbers)

if numbers:
    print("Maximum:", max(numbers))
    print("Minimum:", min(numbers))
    print("Sum:", sum(numbers))
else:
    print("List is empty.")

# List operations.
print("Concatenation:", numbers + [100, 200])
print("Repetition:", numbers * 2)
if numbers:
    print("First element:", numbers[0])
print("Is 10 present?", 10 in numbers)

# List comprehension.
even_numbers = [x for x in numbers if x % 2 == 0]
odd_numbers = [x for x in numbers if x % 2 != 0]
squares = [x * x for x in numbers]

print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)
print("Squares:", squares)

# Demonstrating additional list methods.
demo = [1, 2, 3]
demo.append(4)          # Add one item.
demo.extend([5, 6])     # Add multiple items.
demo.insert(0, 0)       # Insert at index 0.
demo.remove(2)          # Remove the value 2.
demo.pop()              # Remove the last item.
demo.reverse()          # Reverse the list.
print("List methods demonstration:", demo)
