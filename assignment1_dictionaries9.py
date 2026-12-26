students = {
    "Ali": {"Math": 85, "English": 78, "Science": 92},
    "Sara": {"Math": 95, "English": 88, "Science": 90},
    "Usman": {"Math": 55, "English": 70, "Science": 65}
}

top_student = ""
top_average = 0
below_60 = []

for name, marks in students.items():
    average = sum(marks.values()) / len(marks)
    print(f"{name}: {average:.2f}")

    if average > top_average:
        top_average = average
        top_student = name

    for score in marks.values():
        if score < 60:
            below_60.append(name)
            break

print("Highest average:", top_student)
print("Scored below 60:", below_60)