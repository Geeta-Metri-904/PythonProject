"""
    *
   ***
  *****
 *******
*********

"""
n = int(input("Enter a number : "))
for i in range(1, n + 1):  # Loop 1: Counts rows 1 to 5
  for j in range(n - i):  # Loop 2: Prints left spaces
    print(" ", end="")
  for k in range(1, 2 * i):  # Loop 3: Prints stars
    print("*", end="")
  print()  # Jumps to the next line