my_lst = ["a","b","c","d","e"]

end_i = len(my_lst)
print(end_i)
for i in range(0, end_i):
    var = my_lst[i]
    print("Hello " + var)

# Incorrect code salary not increased in actual list
salary_lst_1 = [11,22,21,34,56]
for i in salary_lst_1:
    i = i + 5

print(salary_lst_1)

# Correct code to increase the salary in actual list loop over actual index
salary_lst = [11,22,21,34,56]
end_i = len(salary_lst)
for i in range(0,end_i):
    salary_lst[i] = salary_lst[i] + 5

print("salary increased list is " + str(salary_lst))

salary_lst_new = [11,22,21,34,56]
amazing_lst = [1,4]
end_i = len(salary_lst_new)
for i in range(0,end_i):
    if i in amazing_lst:
        salary_lst_new[i] += 10
    else:
        salary_lst_new[i] += 5

print(salary_lst_new)