
items = [2,True,3.4,1.2]
print(str(items))
items.sort()
print(items)

listText = "Hi how are you".split()
print(listText)

aasStudentsList = ["Thedor", "Mark", "Ms. Tellez", "Niki"]
aasStudentsList.sort()
print(aasStudentsList)
gpaOfStudents = []

gpaOfStudents.append(4.0)
gpaOfStudents.append(3.0)
gpaOfStudents.append(10.0)
gpaOfStudents.append(1000.0)

totalGpa = 0
for i in gpaOfStudents:
    totalGpa += i
print(totalGpa)

aasStudentsList.insert(1,"Clay")
gpaOfStudents.insert(1,400.0)
aasStudentsList.pop(2)
gpaOfStudents.pop(2)

x=0
print(gpaOfStudents.count(4.0))
for i in range(len(gpaOfStudents)):
    if gpaOfStudents[i-x] == 4.0:
        aasStudentsList.pop(i-x)
        gpaOfStudents.pop(i-x)
        x+=1

print(aasStudentsList, gpaOfStudents)
aasStudentsList.sort()
print(aasStudentsList, gpaOfStudents)