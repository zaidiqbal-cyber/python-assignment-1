sentence = input("Enter a sentence: ")

count = {}
for word in sentence.lower().split():
    count[word] = count.get(word, 0) + 1

print(count)