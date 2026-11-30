import os
import json


def load_students():
    if os.path.exists("students.json"):
        with open("students.json", "r") as file:
            students = json.load(file)
            
    else:
        students = []
    
    return students

def save_students(students):
    with open("students.json", "w") as file:
        json.dump(students, file)