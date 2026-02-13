# Basic linear search using Recursion ............
'''
def LinearSearchUsingRec(arr,x,index=0):
    if len(arr) == index:
        return False
    
    ansfromrec = LinearSearchUsingRec(arr, x, index+1)

    # if ansfromrec == True:
    #     return True
    
    # if arr[index] == x:
    #     return True
    # return False

    return arr[index] == x or ansfromrec

print(LinearSearchUsingRec([1,2,5,6,9,8,4,8,7],1,0))
'''

# Linear search using 'better' function/...................

def LinearSearchUsingRecBetter(arr,x,index=0):
    if len(arr) == index:
        return False
    
    if arr[index] == x:
        return True
    
    return LinearSearchUsingRecBetter(arr,x,index+1)

def LinearSearchUsingRec(arr,x,index=0):
    if len(arr) == index:
        return False
    
    ansfromrec = LinearSearchUsingRec(arr, x, index+1)

    # if ansfromrec == True:
    #     return True
    
    # if arr[index] == x:
    #     return True
    # return False

    return arr[index] == x or ansfromrec
arr = [i for i in range(100000)]
print(LinearSearchUsingRecBetter(arr,1,0))

