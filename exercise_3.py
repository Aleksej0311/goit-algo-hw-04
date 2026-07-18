import random
import timeit

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]
        
        merge_sort(L)
        merge_sort(R)
        
        i = j = k = 0
        
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1
        
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

N = 1000
random_list = [random.randint(1, 10000) for _ in range(N)]

merge_sort_time = timeit.timeit(lambda: merge_sort(random_list.copy()), number=100)
print(f"Execution time Merge Sort: {merge_sort_time:.5f} сек.")

insertion_sort_time = timeit.timeit(lambda: insertion_sort(random_list.copy()), number=100)
print(f"Execution time Insertion Sort: {insertion_sort_time:.5f} сек.")

timsort_time = timeit.timeit(lambda: sorted(random_list), number=100)
print(f"Execution time Timsort: {timsort_time:.5f} сек.")
