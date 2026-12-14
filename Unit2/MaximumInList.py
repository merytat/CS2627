listOfNums = []

listOfNums.append(int(input("Enter a number")))
max = listOfNums[0] # maximum is the first one entered

for i in range(4):
    num = int(input("Enter a number"))
    if num > max:
        max = num
    listOfNums.append(num)

print(max)