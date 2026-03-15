# No°5: Parking Fee System

# Input vehicle type and hours
vehicle = input("Enter vehicle type (motorcycle/car/bus): ").lower()
hours = float(input("Enter number of hours parked: "))

# Determine rates
if vehicle == "motorcycle":
    first_hour = 1
    extra_rate = 0.5
elif vehicle == "car":
    first_hour = 2
    extra_rate = 1
elif vehicle == "bus":
    first_hour = 3
    extra_rate = 2
else:
    print("Invalid vehicle type")
    exit()

# Calculate parking fee
if hours <= 1:
    fee = first_hour
else:
    fee = first_hour + (hours - 1) * extra_rate

# Display result
print("Parking fee: $", fee)