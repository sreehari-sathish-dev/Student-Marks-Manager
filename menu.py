from students import add_student, search, view_students, calculate_results
from storage import load_students, save_students


def run_menu():
    students = load_students()
    while True:
        print("===== STUDENT MARKS MANAGER =====")
        print('''
1. Add Student
2. Search Student
3. View All Students
4. Calculate Results
5. Exit
==================================='''
    )
        Menu = input("Enter your choice: ")
        print("===================================")
        if Menu == '1':
            print("Add Student Selected")
            add_student(students)
            save_students(students)
        elif Menu == '2':
            print("Search Students Selected")
            search(students)
        elif Menu == '3':
            print("View All Students selected")
            view_students(students)
        elif Menu == '4':
            print("Calculate Result selected")
            calculate_results(students)
        elif Menu == '5':
            print("Exiting...")
            break
        else:
            print("invalid option")