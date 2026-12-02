# Sum of numbers from the list

list_number = [1,2,3,4,5,6,7,8,9]
sum = 0
for number in list_number:
    sum = sum + number

print("list summation is " + str(sum))

# Finding biggest element from the list
list_number_biggest = [1,2,3,4,9,6,7,8]

current_max = 0
for number in list_number_biggest:
    if number > current_max:
        current_max = number

print("Biggest element is " + str(current_max))

# Removing duplicate elements from the list
movie_lst = ["Endgame","spider","Endgame","Endgame","Inception","spider"]
print(movie_lst[1:4])
original_lst = []

for movie in movie_lst:
    if movie not in original_lst:
        original_lst.append(movie)

print("Original unique elements list is " + str(original_lst))