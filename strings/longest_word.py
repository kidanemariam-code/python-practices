def longest_word(text):
    words = text.split()
    
    max_word = ""

    for word in words:
        if len(word)> len(max_word):
            
            max_word = word
    return max_word
print(longest_word("I love programming in python"))
