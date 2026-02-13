# Left and Right subarray concept

# def merge(arr,s,m,e):
#     left = arr[s:m+1]
#     right = arr[m+1:e+1]
#     i=j=0
#     k=s

# # Merge the 2 halves back into array ........
#     while i < len(left) and j < len(right):
#         if left[i] <= right[j]:
#             arr[k] = left[i]
#             i+=1
#         else:
#             arr[k] = right[j]
#             j+=1
#         k+=1
    
#     while i < len(left):
#         arr[k] = left[i]
#         i+=1
#         k+=1

#     while j < len(right):
#         arr[k] = right[j]
#         j+=1
#         k+=1
        

# def MergeSortUsingRecursion(arr,s,e):
#     if s >= e:
#         return 
    
#     m = s + (e-s)//2

#     MergeSortUsingRecursion(arr,s,m)
#     MergeSortUsingRecursion(arr,m+1,e)

#     merge(arr,s,m,e)
# arr = [2,1,3,6,5,8]
# (MergeSortUsingRecursion(arr,0,len(arr)-1))
# print(arr)


# without using left and right subarray concept
# Using appending concept

def merge(arr,s,m,e):
    i=s
    j=m+1
    ans=[]

    while(i <= m and j <= e):
        if (arr[i] < arr[j]):
            ans.append(arr[i])
            i+=1
        elif (arr[i] > arr[j]):
            ans.append(arr[j])
            j+=1
        elif (arr[i] == arr[j]):
            ans.append(arr[i])
            ans.append(arr[j])
            i+=1
            j+=1
    
    while i <= m:
        ans.append(arr[i])
        i+=1

    while j <= e:
        ans.append(arr[j])
        j+=1

    startofmyans = 0
    startofmylist = s
    while (startofmylist <= e):
        arr[startofmylist] = ans[startofmyans]
        startofmyans+=1
        startofmylist+=1

    return
def MergeSortUsingRecursion(arr,s,e):
    if s >= e:
        return 
    
    m = s + (e-s)//2

    MergeSortUsingRecursion(arr,s,m)
    MergeSortUsingRecursion(arr,m+1,e)
    merge(arr,s,m,e)
arr = [2,1,3,6,5,8]
(MergeSortUsingRecursion(arr,0,len(arr)-1))
print(arr)