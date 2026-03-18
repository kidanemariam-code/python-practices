def frequent_word(text):
    freq = {}
    splited = text.split()
    for word in splited:
         if word not in freq:
             freq[word]=1
         else:
             freq[word]+=1
    frequent = 0
    most_word = ""
    for word in freq:
        if freq[word] > frequent:
            frequent = freq[word]
            most_word = word
    return most_word
print (frequent_word("apple banana apple orange banana apple"))

