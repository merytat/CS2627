number = input("Enter a number: ")

index = len(number) - 1 #Control Variable and the largest valid index

while index >= 0: # what condition will keep me looping
    print(number[index])
    # change for CV
    index = index -1

print("treated as a number")
number2 = int(number)

while number2 > 0:
    print(number2 % 10)
    number2 = number2 // 10