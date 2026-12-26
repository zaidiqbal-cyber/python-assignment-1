# Given items = [3, 5, 3, 8, 5, 9, 1, 8] , make a 
#new list with duplicates removed while keeping the original order. 
#Output: [3, 5, 8, 9, 1]
items=[3,5,3,8,5,9,1,8]
list=[]

for i in range(len(items)):
    j=0
    while j<i and items[j] !=items[i]:
     j=j+1
    if i==j:
     list.append(items[i])
print(list)

