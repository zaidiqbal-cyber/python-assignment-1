#take a sentence as input and see how many words it contain and the longest one 
sentence='I am learning python programming'
word=sentence.split()
count=len(word)
longest=''
for i in word:
    if len(i)>len(longest):
      longest=i

print('total words are: ',count)
print('the longest word is: ',longest)
