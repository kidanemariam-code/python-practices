def analyze_sentence(text):
    words = text.split()
    total = len(words)
    print ("words: ",total)
    longest = ""
    for word in words:
        if len(word)> len(longest):
            longest = word
    print ("longest_word: ",longest )
    counting ={}
    for word in words:
        if word not in counting:
            counting[word] = 1
        else:
            counting[word] += 1
    freq = ''
    count = 0 
    for w in counting:
        if counting[w] > count:
            count = counting[w]
            freq = w
    print ("most frequent word: ", freq)
    return total, longest, freq

        
print(analyze_sentence("I love python because python is powerful"))