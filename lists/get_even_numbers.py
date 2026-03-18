#create a list of even numbers from the given numbers
def get_even_numbers(numbers):
    even_numbers= []
    for num in numbers:
        if num % 2==0:
            even_numbers.append(num)
    return even_numbers
print(get_even_numbers([1,2,3,4,5,6,7,8,9]))
"""def get_even_numbers(numbers):
       return [num for num in numbers if num % 2 == 0  ]"""