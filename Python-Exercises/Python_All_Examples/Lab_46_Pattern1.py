"""
Enter a Number : 5
* * * * *
* * * * *
* * * * *
* * * * *
* * * * *
"""

n = int(input("Enter a Number : "))
for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()