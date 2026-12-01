#! python3

# Have the user enter a number 
# Determine if the number is an integer
# 1 mark

# Inputs:
# a number

# Outputs:
# "the number is an integer"
# "the number is not an integer"

a=float(input("Enter a number"))
if a%1 == 0:
    print(f"The number {a} is an integer")
else:
    print(f"The number {a} is not an integer")