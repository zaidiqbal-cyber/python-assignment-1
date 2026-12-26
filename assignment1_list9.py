#Using list comprehensions only, create: the squares of 1 
#to 10; the numbers from 1 to 50 divisible by 7; and the uppercase version of ["ali", "sara", "ahmed"] .

list=[i*i for i in [1,2,3,4,5,6,7,8,9,10]]
print(list)
list1=[i for i in range(1,50) if i%7==0]
print(list1)
list3=[i.upper() for i in ['ali','sara','ahmed']]
print(list3)