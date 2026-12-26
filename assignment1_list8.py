# Given a = [1, 2, 3, 4, 5] and b = [4, 5, 6, 7] , 
#print a list of the elements found in both.
#Output: [4, 5]
a=[1,2,3,4,5]
b=[4,5,7]
c=[]
for i in a:
    for j in b:
     if i==j:
        c.append(i)
print('the list that contain both list element', c)
