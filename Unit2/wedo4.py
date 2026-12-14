
start = 4
for value in range(0,4):
    for value2 in range (start,0,-1):
        print (value2, end=" ")
    start = start -1
    print()

for value in range(4,0,-1):
    for value2 in range (value,0,-1):
        print(value2, end=" ")
    print()