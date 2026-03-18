def first_repeating(text):
    counting = {}
    repeated = []
    #counting the frequency of each word
    for l in text:
        if l not in counting:
            counting[l] = 1
        else:
            counting[l] += 1
    #finding the first to repeat
    for r in text:
        if counting[r] != 1:
            
            return r
    return None
print (first_repeating("programming"))