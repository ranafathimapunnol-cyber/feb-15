even = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for i in even:
    if i % 2 == 0:
        print(i)

even = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = [i for i in even if i % 2 == 0]
print(even_numbers)