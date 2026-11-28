fact = int(input("Enter a number to get the factorial value "))
num = 1
for i in range(1, fact+1):
    num = num * i
print(num)