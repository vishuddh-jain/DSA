'''
Here the recursion is happening first and then on the basis of those recusive calls 
we are checking the conditions applied in our code 
'''

def checksorted(arr):
    if len(arr) == 0 or len(arr) ==1:
        return True
    ans = checksorted(arr[1:])

    if arr[0] < arr[1]:
        return ans
    else:
        return False
    
print(checksorted([2,5,7,9,10]))


'''
Here in this code the list comprehension has done its work before and after the list is made the first condition 
checked is that "if arr[0] >= arr[1]:" and if this satisfies function returns False
'''

def checksorted2(arr):
    if len(arr) == 0 or len(arr) ==1:
        return True
    
    if arr[0] >= arr[1]:
        return False
    
    return checksorted2(arr[1:])
    
l3 = [i for i in range(1000,1,-1)]
# print(l3)
print(checksorted2(l3))
