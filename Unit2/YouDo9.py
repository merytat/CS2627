
# categories for loop
for _ in range(3):
    category = input("Enter a category: ")
    # per category loop
    text = ""
    for j in range(3):
        something = input("Enter something in category " + category + ": ")
        text = text + something + " "
    print("Category " + category + ": " + text)

