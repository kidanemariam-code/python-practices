#count the vowel letters from the given string
def count_vowels(text):
    count = 0
    for letter in text.lower():
        if letter in 'aeiou':
            count += 1
    return count
print(count_vowels("programinga is my favourite"))
"""" def count_vowels(text):
        return sum(1 for i in text.lower() if i in 'aeiou') """