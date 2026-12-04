def student_result(name, *marks, **details):
    if len(marks) == 0:
        return 0, 0, 0

    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)

    return total, average, highest

student_name = input("Enter student name: ")
roll_number = input("Enter roll number: ")
student_class = input("Enter class: ")

number_of_subjects = int(input("Enter number of subjects: "))
marks = []

for i in range(number_of_subjects):
    mark = float(input("Enter marks for subject " + str(i + 1) + ": "))
    marks.append(mark)

total, average, highest = student_result(
    student_name,
    *marks,
    roll_number=roll_number,
    student_class=student_class
)

print("\n----- STUDENT RESULT -----")
print(f"Name       : {student_name}")
print(f"Roll No.   : {roll_number}")
print(f"Class      : {student_class}")
print(f"Total      : {total}")
print(f"Average    : {average:.2f}")
print(f"Highest    : {highest}")
