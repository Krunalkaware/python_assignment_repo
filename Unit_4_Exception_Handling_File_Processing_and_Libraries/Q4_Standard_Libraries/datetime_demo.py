# Unit 4 - Q4(3): datetime standard library

from datetime import datetime, date

now = datetime.now()
print("Current date and time:", now)
print("Day:", now.day)
print("Month:", now.month)
print("Year:", now.year)

# Calculate difference between two dates.
date1_text = input("Enter first date (YYYY-MM-DD): ")
date2_text = input("Enter second date (YYYY-MM-DD): ")

date1 = date.fromisoformat(date1_text)
date2 = date.fromisoformat(date2_text)

difference = date2 - date1
print("Difference in days:", abs(difference.days))
