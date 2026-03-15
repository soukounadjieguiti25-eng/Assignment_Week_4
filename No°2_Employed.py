# No°2:Employee Bonus Calculation

# Input salary and years of service
salary = float(input("Enter employee salary: "))
years = int(input("Enter years of service: "))

# Calculate bonus
if years >= 10:
    bonus = salary * 0.25
elif years >= 5:
    bonus = salary * 0.15
elif years >= 1:
    bonus = salary * 0.05
else:
    bonus = 0

# Display bonus
print("Employee bonus: $", bonus)