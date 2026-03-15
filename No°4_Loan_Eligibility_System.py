#No°4: Loan Eligibility System

# Input data
salary = float(input("Enter salary: "))
credit_score = int(input("Enter credit score: "))
employment_years = float(input("Enter years of employment: "))

# Count satisfied conditions
conditions = 0

if salary >= 3000:
    conditions += 1

if credit_score >= 650:
    conditions += 1

if employment_years >= 2:
    conditions += 1

# Decision
if conditions == 3:
    print("Loan Approved")
elif conditions == 2:
    print("Conditional Approval")
else:
    print("Loan Rejected")