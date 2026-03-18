def count_frequency(text):
     counting = {}
     splited = text.split()
     for word in splited:
         if word not in counting:
             counting[word]=1
         else:
             counting[word]+=1
     return counting
print (count_frequency("apple banana apple orange banana"))
