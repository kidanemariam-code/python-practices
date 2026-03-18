#A number a is power of b if it is divisible by b and if a/b is a
#power of b. Write a function named power(a,b) which
#requires two arguments (a and b) and returns True if a is a
#power of b.
def power(a,b):
    if a <1 or b<= 1:
        return False
    while a%b ==0:
        a = a//b
    return a == 1
print(power(1,3))
   