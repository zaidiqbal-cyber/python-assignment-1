def calculate_grade(marks):
    if marks < 0 or marks > 100:
        return "Invalid marks"
    elif marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "Fail"

def report(students):
    passed = 0
    for name, marks in students.items():
        print(name, marks, calculate_grade(marks))
        if 50 <= marks <= 100:
            passed += 1
    print("Students passed:", passed)

report({"Ali": 85, "Sara": 92, "Usman": 45})