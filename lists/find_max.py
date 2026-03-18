#find a max from the given list without using max()
def find_max(numbers):
    max_num=numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num
print (find_max([670,100,98,99,150]))
    
