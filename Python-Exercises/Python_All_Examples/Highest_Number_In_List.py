numbers = [10, 45, 23, 89, 12]

largest_number = []

for i in numbers:
    largest_number.append(i)
    for j in largest_number:
        if numbers[i] > largest_number[j]:
            print("largest number is", i)
print(largest_number)
