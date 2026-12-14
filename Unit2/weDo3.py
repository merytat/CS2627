#
# # accumulator step 1
# total = 0
#
# for i in range(3):
#     grade = int(input("Enter grade " + str(i+1) + ": "))
#     # accumulator step 2
#     total += grade
#
# total = total / 3
# print("Your average is: ", total)
#
#
# # with a while loop

# Python program to calculate the average grade for a student
total = 0 # accumulator
counter = 0 # counter
grade = int(input("Enter a grade or -1 to exit")) # control var

while grade >= 0:
    counter += 1
    total += grade
    grade = int(input("Enter a grade or -1 to exit"))

average = total / counter
print(average)
