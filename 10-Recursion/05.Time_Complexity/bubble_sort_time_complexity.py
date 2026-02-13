import time
import numpy as np
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

def measure_time_bubble_sort():
    input_sizes = [10**i for i in range (1,7)]

    for size in input_sizes:
        arr = np.arange(size,0,-1) #create an array from size to 1
        start_time = time.time_ns() # get the start time in nanosec
        bubble_sort(arr) # sort the array using bubble sorting
        end_time = time.time_ns() # get the end time in nanosec
        print(f"Time Taken to sort an array of size {size}: {end_time - start_time} nanoseconds")
        

measure_time_bubble_sort()
