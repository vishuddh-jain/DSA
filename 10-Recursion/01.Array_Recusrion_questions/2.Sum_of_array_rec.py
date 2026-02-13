# Sum of an array using recursion

def sumArray(arr):
    ans = 0
    if len(arr) == 0:
        return 0

    smallans = sumArray(arr[1:])
    ans = arr[0] + smallans
    return ans

print(sumArray([1,2,3,4,5]))    


# Tail Recursion for this code ............

def sumArray_tail (arr, accumulator = 0):
    if len(arr) == 0:
        return accumulator
    
    accumulator+=arr[0]

    return sumArray_tail(arr[1:], accumulator)

print(sumArray_tail([5,6,7,8,9]))

