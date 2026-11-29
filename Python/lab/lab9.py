# Building a Range of Numbers Generator

def range_of_numbers(start_num, end_num):
    if start_num == end_num:
        return [start_num]
    
    numbers = range_of_numbers(start_num + 1, end_num)
    numbers.insert(0, start_num)
    return numbers