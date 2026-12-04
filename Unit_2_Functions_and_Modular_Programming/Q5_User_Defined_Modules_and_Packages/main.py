import arithmetic

from arithmetic import add, subtract

from student import show_student, calculate_result

print("Addition using full module:", arithmetic.add(10, 5))
print("Multiplication using full module:", arithmetic.multiply(10, 5))
print("Division using full module:", arithmetic.divide(10, 5))

print("Addition using selected import:", add(20, 10))
print("Subtraction using selected import:", subtract(20, 10))

show_student("Amit", "101", "MCA")
marks = [78, 85, 90, 69]
total, average, highest = calculate_result(marks)

print("\n----- STUDENT RESULT -----")
print("Marks:", marks)
print("Total:", total)
print("Average:", round(average, 2))
print("Highest:", highest)
