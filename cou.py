
array = [12, 7, 9, 20, 15, 18, 21, 30, 33]

even_count = 0
odd_count = 0

for i in array:
    if i % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even numbers:", even_count)
print("Odd numbers:", odd_count)