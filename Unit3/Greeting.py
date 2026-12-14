def morning():
    print("Good morning! It will be a lovely day")

def afternoon():
    print("Good afternoon! I hope you are having a lovely day!")

def evening():
    print("Good evening! I hope you had a lovely day!")


time = int(input("What time of day is it? (1 - morning, 2 - afternoon, 3 - evening) "))
if time == 1:
    morning()
elif time == 2:
    afternoon()
elif time == 3:
    evening()
else:
    print("wrong input")



# version 2 with parameters

def greet(time = 1):
    if time == 1:
        print("Good morning! It will be a lovely day")
    elif time == 2:
        print("Good afternoon! I hope you are having a lovely day!")
    elif time == 3:
        print("Good evening! I hope you had a lovely day!")

greet()
greet(2)