import random

randomNums = []
for _ in range(5):
    randomNums.append(random.randint(1,10))

print(randomNums) # testing

searchValue = int(input("Enter the number you are looking for: "))

# loop through the list - traverse the list
# if statement to find searchValue
# counter algorithm
# empty list to hold indexes

counter = 0
index = 0  # to keep track of the indexes of each num
indexesList = []
for num in randomNums:
    if (num == searchValue):
        counter+=1
        indexesList.append(index)
    index += 1

print(str(searchValue) , "is in the list " , str(counter), "times: ",  indexesList)

# another for loop!
counter = 0
indexesList = []
for index, num in enumerate(randomNums):
    if (num == searchValue):
        counter+=1
        indexesList.append(index)

print(str(searchValue) , "is in the list " , str(counter), "times: ",  indexesList)