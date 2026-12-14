min = int(input("Enter the min"))
max = int(input("Enter the max"))

# range all numbers and avoid printing evens
for index in range(min,max+1):
    if index % 2 != 0:
        print(index)

# check for min first and then range
if min % 2 != 1:
    min += 1
for index in range(min,max+1,2):
    print(index)
