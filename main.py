def next():
    while True:
        reenter = input("Add another student? (y/n): ").lower()
        if reenter == 'y':
            return True
        elif reenter == 'n':
            return False
        else:
            print("Please enter y or n.")

def search(students):
    ser = input("Enter student name to search:").lower()
    found = False
    for student in students:
        if ser == student['name'].lower():
            print("Student found!")
            print("name:", student['name'])
            print('age: ', student['age'])
            print('marks: ', student['marks'])
            found = True

    if found == False:
        print(ser," Student not found!")


running = True
students = []
while running:
    N = input("Enter student name: ")
    A = int(input("Enter student age: "))
    M = int(input("Enter marks: "))
    print("Student added!")
    print("__"*20)
    d= {'name':N,'age':A,'marks':M}


    students.append(d)
    running = next()

search(students)

for student in students:
    print(student["name"])
for student in students:
    print(student["marks"])

total = 0

for student in students:
    total = total + student["marks"]

if len(students) > 0:
    average = total / len(students)

highest = 0

for student in students:
    if student["marks"] > highest:
        highest = student["marks"]
        topper = student["name"]


print(f'topper: {topper}',
      f"Highest marks: {highest}",
      f"Average: {average}")