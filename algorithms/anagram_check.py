def anagram_check(text1, text2):
    return sorted(text1) == sorted(text2)
print (anagram_check("silent", "listen"))