def partition(arr,s,e):
    pivot = arr[e]

    i=s
    right_position = s

    while (i <= e-1):
        if arr[i] < pivot:
            right_position+=1
        i+=1

    arr[right_position], arr[e] = arr[e], arr[right_position]
    pivotindex = right_position
    
    start = s
    end = e

    while start< pivotindex and end > pivotindex:
        if arr[start] < arr[pivotindex]:
            start+=1
        elif arr[end] >= arr[pivotindex]:
            end-=1
        else:
            arr[start], arr[end] = arr[end], arr[start]
            start+=1
            end-=1
    return pivotindex

def Quick_sort(arr,s,e):
    if s>=e:
        return
    
    pivotindex = partition(arr,s,e)

    Quick_sort(arr,s,pivotindex-1)
    Quick_sort(arr,pivotindex+1,e)
    
    return

arr = [3,6,1,2,7,5,4]
Quick_sort(arr,0,len(arr)-1)
print(arr)