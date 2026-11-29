def add_student(students):
    N = input("Enter student name: ")

    A = int(input("Enter age: "))
    M = int(input("Enter marks: "))

    d = {'name': N, 'age': A, 'marks': M}
    students.append(d)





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
