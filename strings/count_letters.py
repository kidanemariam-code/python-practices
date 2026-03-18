def count_letters(text):
    each = list(text)
    
    counting = {}
    for letter in each:
        if letter != ' ':
            if letter not in counting:
                counting[letter] = 1
            
            else:
              counting[letter] += 1
        

    return counting
print (count_letters("data science"))