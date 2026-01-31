# Create individual functions for different operators - addition, subtraction, division, multiplication and return the output value.
def add(a,b):
    return a+b
def subtract(a, b):
    return a-b
def divide(a, b):
    return a/b
def multiply(a, b):
    return a*b


num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("Enter the number corresponding to the intended operation.") 
print("1 is for addition.")
print("2 is for subtraction.")
print("3 is for division.")
print("4 is for multiplication")
operation = int(input())

if operation == 1:
    print(add(num1, num2))
elif operation == 2:
    print(subtract(num1, num2))
elif operation == 3:
    print(divide(num1, num2))
else:
    print(multiply(num1, num2))