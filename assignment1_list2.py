#Given marks = [78, 85, 62, 90, 71] , print the total, the 
#average (2 decimal places), the highest and the lowest mark. 
#Output: Total: 386, Average: 77.20, Highest: 90, Lowest: 62
marks=[78,85,62,90,71]
average=0.00
sum=0
highest=marks[0]
lowest=marks[0]

for i in range(len(marks)):
 sum+=marks[i]
print(sum)
average=sum/505*100
 
if marks[i]>highest:
    highest=marks[i]
elif marks[i]<lowest:
   lowest=marks[i]


print('the total marks are: ',sum)
print (f'the averaver is {average:.2f}')
print('the highest marks are :',highest)
print('the lowest marks are :',lowest)
