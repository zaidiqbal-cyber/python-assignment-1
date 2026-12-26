# Given students = [["Ali", 85], ["Sara", 92], ["Usman", 
#78], ["Ayesha", 95]] , print each student’s name and marks, then print the name of the topper and the class average.
#Output: Topper: Ayesha (95) , Class average: 87.5
student=[['Ali',85],['Sara',92],['Usman',78],['Ayesha',95]]
total=0
topper=student[0]
for i in range(len(student)):
    print(student[i][0],student[i][1])
    total=total+student[i][1]
    if student[i][1]>topper[1]:
        topper=student[i]
average=total/len(student)
print(f'topper:{topper[0]} ({topper[1]})')
print('class average:',average)
    