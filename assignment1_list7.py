#Start with an empty list. Keep taking item names as input until 
#the user types done , then print the items numbered.
#Output: 1. Milk , 2. Bread , 3. Egg
list=[]
while True:
    item=input('enter your item(or done):')
    if item.lower()=='done':
        break
    list.append(item)
for i in range(len(list)):
    print(f'{i+1},{list[i]}')

