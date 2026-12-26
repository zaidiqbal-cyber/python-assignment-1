#Find the second largest number in [45, 12, 89, 67, 89, 23] without using sort() .
#Output: Second largest: 67
list=[45,12,89,67,89,23]
largest=0
second=0
for i in list:
    if i>largest:
        second=largest
        largest=i
    elif i>second and i!=largest:
        second=i
print('the second largest number is: ',second)