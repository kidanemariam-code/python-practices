#Write the recursive function product(n) which requires an
#integer number n as argument and returns its product with all
#natural numbers that precede it. For example, product(4)
#must return 24 = 4 · 3 · 2 · 1
from math import factorial
def product(n):
    if n == 0:
        return 1
    return n * product(n-1)
print (product(6))