# LINEAR SEARCH CODE 
"""
def linear_search(arr, target):
    size = len(arr)
    for index in range(size):
        if(arr[index] == target):
            return index
            
    return -1
    
my_list = [10,23,45,70,11]
target = 45
print(linear_search(my_list, target))

"""

# BINARY SEARCH CODE...............
'''
def binary_search(arr, target):
    size = len(arr)
    start = 0
    end = size -1
    while start <= end:
        mid = (start + end) //2
        if arr[mid] == target:
            return mid
        elif(arr[mid] < target):
            start = mid +1
        elif(arr[mid] > target):
            end = mid -1
    else: 
        return -1

my_list = [10,23,35,45,50,70,85]
target = 502
result = binary_search(my_list, target)
print(result)
'''
# BUBBLE SORT CODE...............
'''
def swap(a,b):
    temp =a
    a =b
    b =temp
    return a,b
def bubble_sort(arr):
    n = len(arr)
    
    for passes in range(n):
        for j in range(n - 1 - passes):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = swap(arr[j], arr[j+1]) 
                # in python we can direcctly swap elements like :
                # arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
my_list = [64,34,25,12,22,1]
print(bubble_sort(my_list))
'''

# SELECTION SORT CODE...........
'''
def selection_sort(lst):
    n = len(lst)
    for i in range(n):
        min_index =i 
        for j in range(i +1,n):
            if (lst[j] < lst[min_index]):
                min_index = j
        lst[i], lst[min_index] = lst[min_index], lst[i]
    return lst

my_list = [5,4,3,2,1]
print(selection_sort(my_list))
'''

