def first (text):
    repated = []
    #counting
    counting = {}
    for l in text:
        if l not in counting:
            counting[l] = 1
        else:
            counting[l] += 1
    #find the first non-repating
    for r in text:
        if counting[r] ==1:
            repated.append(r)
    return repated[0]
print (first("programming"))
