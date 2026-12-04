# results.py - functions related to student marks.


def calculate_result(marks):
    if len(marks) == 0:
        return 0, 0, 0

    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)
    return total, average, highest
