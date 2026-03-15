# No°3:Triangle Type Calculator

# Input the three sides
a = float(input("Enter side A: "))
b = float(input("Enter side B: "))
c = float(input("Enter side C: "))

# Determine triangle type
if a == b and b == c:
    print("The triangle is Equilateral.")
elif a == b or a == c or b == c:
    print("The triangle is Isosceles.")
else:
    print("The triangle is Scalene.")

