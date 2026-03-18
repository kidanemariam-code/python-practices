def duplicate_num(numbers):
    check =[]
    duplicate = []
    for n in numbers:
        if n not in check:
            check.append(n)
        else:
            if n not in duplicate:
                duplicate.append(n)
            
    return duplicate
print (duplicate_num([1,2,3,2,4,5,1,6]))
