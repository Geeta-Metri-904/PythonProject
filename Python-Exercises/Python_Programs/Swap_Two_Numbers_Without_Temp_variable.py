# Write a Python program to swap two variables without temp variable.

a = int(input("Enter a first number : "))
b = int(input("Enter a second number : "))

print(f"original values of a = {a} and b = {b} ")

a, b = b, a

print(f"Swapped values of a = {a} and b = {b} ")
