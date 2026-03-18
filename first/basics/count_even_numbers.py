def count_even_numbers(numbers):
    count=0
    for i in numbers:
        if i % 2 == 0:
            count = count + 1
    return count
print(count_even_numbers([1,2,3,4,5,8,10,10]))