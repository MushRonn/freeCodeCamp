# Implement the Quicksort Algorithm
# 11th Lab Project in freeCodeCamp

def quick_sort(array):
    if len(array) <= 1:
        return array[:]
    
    pivot = array[0]
    
    less_than_pivot = [number for number in array if number < pivot]
    equal_to_pivot = [number for number in array if number == pivot]
    greater_than_pivot = [number for number in array if number > pivot]
    
    return(
        quick_sort(less_than_pivot)
        + equal_to_pivot
        + quick_sort(greater_than_pivot)
    )