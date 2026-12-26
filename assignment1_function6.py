def count_vowels(text):
    count = 0
    for letter in text.lower():
        if letter in "aeiou":
            count += 1
    return count

def reverse_words(sentence):
    words = sentence.split()
    return " ".join(words[::-1])

print(count_vowels("I love Python"))
print(reverse_words("I love Python"))