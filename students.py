def add_student(students):
    while True:
        N = input("Enter student name: ").strip().lower()
        if N == "":
            print("Name cannot be empty!")
        else:
            exists = False
            for student in students:
                if N == student['name'].lower():
                    exists = True
            if exists:
                print("Student already exists")
            else:
                break
            
    while True:
        try:
            A = int(input("Enter age: "))
            if 1 <= A <= 120:
                break
            else:
                print("enter a number between(0-120)")
           
        except ValueError:
            print("Enter a valid number!")
    while True:
        try:
            M = int(input("Enter marks: "))
            if M <= 100 and M >= 0:
                print("Marks added!")
                break
            else:
                print("enter a number between(0-100)")
        except ValueError:
            print("Enter a valid number!")

    d = {'name': N, 'age': A, 'marks': M}
    students.append(d)





def search(students):
    ser = input("Enter student name to search:").lower().strip()
    found = False
    for student in students:
        if ser == student['name'].lower():
            print("Student found!")
            print("name:", student['name'])
            print('age: ', student['age'])
            print('marks: ', student['marks'])
            found = True
    if not found:
        print("Student not found!")

def view_students(students):
    if len(students) == 0:
        print("No student records found.")
    else:
        for student in students:
            print("Name:", student['name'])
            print("Age:", student['age'])
            print("Marks:", student['marks'])
            print("--------------------")


def calculate_results(students):
    if len(students) == 0:
        print("No student records available.")
    else:
        total = 0

        for student in students:
            total = total + student["marks"]


        highest = students[0]["marks"]
        topper = students[0]["name"]
        average = total / len(students)
        for student in students:
            if student["marks"] > highest:
                highest = student["marks"]
                topper = student["name"]

        print("Topper:", topper)
        print("Highest Marks:", highest)
        print("Average:", average)
