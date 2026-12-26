#Take a word as input and print how many times each 
#character appears, without printing any character twice.
#Input: banana
#Output: b: 1, a: 3, n: 2
word=input('enter your word: ')
word1=''
for i in word:
    if i not in word1:
        count=0
        for j in word:
            if i==j:
             count+=1
        print(i,'appeared',count)
        word1+=i


