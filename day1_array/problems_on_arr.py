#print all even numbers from arr
arr = [10,15,22,33,40,55]
for num in arr:
    if num % 2 == 0:
        print('even numbers :' , num)

# count numbers grater than 50
arr2 = [12,34,56,54,12,89]
count = 0 
for n in arr2:
    if n>50:
        count +=1
print('numbers gt 50 :', count)        

# find maximun number without max 
arr3 = [3,2,4,5,6,7]
max_value = arr3[0]
for n in arr3:
    if n > max_value:
        max_value = n

print('max value is ', max_value)        