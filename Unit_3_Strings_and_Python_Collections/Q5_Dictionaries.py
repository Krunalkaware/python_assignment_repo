employees = {
    101: {"name": "Amit", "department": "IT", "salary": 45000},
    102: {"name": "Neha", "department": "HR", "salary": 35000},
    103: {"name": "Ravi", "department": "IT", "salary": 60000}
}

print("Employee records:", employees)

employees[104] = {
    "name": "Priya",
    "department": "Finance",
    "salary": 50000
}

employees[102]["salary"] = 40000

del employees[103]

print("\nEmployee IDs:", employees.keys())
print("Employee records:", employees.values())
print("ID and details:")
for employee_id, details in employees.items():
    print(employee_id, details)

search_id = int(input("\nEnter employee ID to search: "))
if search_id in employees:
    print("Employee found:", employees[search_id])
else:
    print("Employee not found.")

limit = int(input("Enter salary limit: "))
high_salary = {
    employee_id: details
    for employee_id, details in employees.items()
    if details["salary"] > limit
}

print("Employees earning above", limit, ":", high_salary)
