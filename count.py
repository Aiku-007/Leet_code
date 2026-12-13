array= [12, 7, 9, 20, 15, 18, 21, 30, 33]
count=0;
old_count=0;

for i in array:
    if i%2==0:
        count=count+1
    else:
        old_count=old_count+1

print("Even numbers:",count)
print("Odd numbers:",old_count)





