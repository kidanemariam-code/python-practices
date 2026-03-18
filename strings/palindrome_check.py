def palindrome_check(text):
    reverse = ""
    
    for i in range(len(text)-1, -1 , -1):
        reverse += text[i] 
    
    return reverse == text
print (palindrome_check("madam"))
print (palindrome_check("racecar"))
print (palindrome_check("python"))