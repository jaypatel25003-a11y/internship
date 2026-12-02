#Check if a number lies within a given range
number = int(input("Enter a number: "))
lower = int(input("Enter the lower bound: "))
upper = int(input("Enter the upper bound: "))
if lower <= number <= upper:
    print("The number lies within the given range.")
else:
    print("The number does not lie within the given range.")