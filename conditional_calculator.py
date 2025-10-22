# num = input("Type a number.\n")
# num = int(num)
# if num % 2 == 0:
#     print(f"{num} is an even number.")
# elif num % 5 == 0:
#     print(f"{num} is divisible by 5")
# else:
#     print(f"{num} is an odd number.")
# print("Done.")
"""
Filename: simple_calculator.py
Author: <Holtslander, Henry>
Created: <08/28/2025>
Instructor: Holtslander
"""

num1 = input("Please input your first number without any commas.\n")
op = input("Please type an operator.\n"
           "For addition enter: +\n"
           "For subtraction enter: -\n"
           "For multiplication enter: *\n"
           "For division enter: /\n")
num2 = input("Please input your second number without any commas.\n")

num1 = int(num1)
num2 = int(num2)

if op == "+":
    print(f"{num1} + {num2} = {num1 + num2}")
elif op == "-":
    print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")






