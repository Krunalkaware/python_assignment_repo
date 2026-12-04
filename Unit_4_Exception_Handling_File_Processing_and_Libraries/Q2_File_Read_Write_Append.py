# Unit 4 - Q2: File Handling - Read, Write and Append

file_name = "student.txt"

# Write mode creates the file or replaces its old contents.
file = open(file_name, "w")
name = input("Enter student name: ")
roll = input("Enter roll number: ")
file.write("Name: " + name + "\n")
file.write("Roll Number: " + roll + "\n")
file.close()
print("Student details written to file.")

# Read and display complete contents.
file = open(file_name, "r")
print("\nComplete file contents:")
print(file.read())
file.close()

# Append mode adds new information without deleting old information.
file = open(file_name, "a")
extra_name = input("Enter another student name to append: ")
extra_roll = input("Enter roll number: ")
file.write("\nName: " + extra_name + "\n")
file.write("Roll Number: " + extra_roll + "\n")
file.close()

# Read file line by line.
file = open(file_name, "r")
print("\nFile contents line by line:")
for line in file:
    print(line, end="")
file.close()

# readlines() returns all lines as a list.
file = open(file_name, "r")
all_lines = file.readlines()
print("\n\nAll lines using readlines():")
print(all_lines)
file.close()
