# No°1:Electricity Bill Calculation

# Ask the user to enter electricity usage in kWh
usage = float(input("Enter electricity usage (kWh): "))

# Calculate price based on usage
if usage <= 100:
    cost = usage * 0.10
elif usage <= 300:
    cost = usage * 0.15
else:
    cost = usage * 0.20

# Display total bill
print("Total electricity bill: $", cost)