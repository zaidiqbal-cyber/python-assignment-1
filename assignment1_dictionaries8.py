term1 = {"Math": 80, "English": 70}
term2 = {"Math": 90, "Science": 85}

total = term1.copy()
for subject, marks in term2.items():
    total[subject] = total.get(subject, 0) + marks

print(total)