greeting = "hello"

print(greeting[1])  # e
print(len(greeting)) # 5

for i in greeting:
	print(i)

longGreeting = "Hey, how are you, good to see you"
listGreeting = longGreeting.split()

for i in listGreeting:
    print(i)

print(" ".join(listGreeting))
