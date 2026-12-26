#take a word as input and count how many vowels it has
#it should work for both upper and lower case.
msg=str(input('enter the word:'))
count=0
for i in msg:
    if i in 'aeiouAEIOU':
        count+=1

print('the number of vowels in this word are :',count)
