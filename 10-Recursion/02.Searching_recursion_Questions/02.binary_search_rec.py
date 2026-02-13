def BinarySearchUsingRecursionHelper(arr, x, s, e):
    if (s>e):
        return False
    
    m = s + (e-s)//2

    if arr[m] == x:
        return True
    
    if arr[m] > x:
        return BinarySearchUsingRecursionHelper(arr,x,s,m-1)
    return BinarySearchUsingRecursionHelper(arr,x,m+1,e)


def BinarySearchUsingRecursion(arr,x):
    return BinarySearchUsingRecursionHelper(arr,x,0,len(arr)-1)

print(BinarySearchUsingRecursion([0,1,3,6,7,8,15,30],3056))

# Using List Comprehension ...................

def BinarySearchUsingRecursionHelper(arr, x, s, e):
    if (s>e):
        return False
    
    m = s + (e-s)//2

    if arr[m] == x:
        return True
    
    if arr[m] > x:
        return BinarySearchUsingRecursionHelper(arr,x,s,m-1)
    return BinarySearchUsingRecursionHelper(arr,x,m+1,e)


def BinarySearchUsingRecursion(arr,x):
    return BinarySearchUsingRecursionHelper(arr,x,0,len(arr)-1)

arr = [i for i in range(10000)]
print(BinarySearchUsingRecursion(arr,125))