# Given nums = [12, 7, 33, 40, 18, 5, 21] , create two 
#new lists, one with even numbers and one with odd numbers, and print both.
nums=[12,7,33,40,18,5,21]
list1=[]
list2=[]
for i in nums:
    if i%2 ==0:
        list1.append(i)
    else:
        list2.append(i)

print("the list that contain the even number:",list1)
print('the list that contain the odd number:',list2)