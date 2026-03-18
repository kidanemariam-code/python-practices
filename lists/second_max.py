def second_max(numbers):
    largest = numbers[0]
    second_largest = numbers[0]
    for n in numbers:
        if n > largest:
            
            second_largest = largest
            largest = n 
        elif n > second_largest and n!= largest:
            second_largest = n 
    
    return second_largest
    
print (second_max([10,5,8,20,15,25]))
