roll_numbers = (101, 102, 103, 104, 105)
print("Tuple:", roll_numbers)
print("Tuple elements:")
for roll in roll_numbers:
    print(roll)

print("Tuple indexing:", roll_numbers[0])
print("Tuple slicing:", roll_numbers[1:4])
print("Tuple concatenation:", roll_numbers + (106, 107))

course_a = {101, 102, 103, 104}
course_b = {103, 104, 105, 106}

print("\nUnion:", course_a | course_b)
print("Intersection:", course_a & course_b)
print("Difference A - B:", course_a - course_b)
print("Symmetric difference:", course_a ^ course_b)

print("Is A subset of B?", course_a.issubset(course_b))
print("Is A superset of B?", course_a.issuperset(course_b))

course_a.add(107)
print("After add:", course_a)
course_a.discard(101)
print("After remove:", course_a)

even_squares = {x * x for x in range(1, 11) if x % 2 == 0}
print("Squares of even numbers:", even_squares)
