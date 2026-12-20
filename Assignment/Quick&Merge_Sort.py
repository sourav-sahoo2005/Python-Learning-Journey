import time
import random

original_list = [42,  -15,  7,  88,  0,  23,  -15,  64,  19,  102,  -3,  42,  55,  11,  73,  -91,  28,  36,  0,  94,  5,  -1,  64,  17,  49]

# --- MERGE SORT ---
def Merge(low, mid, high, New_list, Sorted_list):
    l = low
    i = low
    m = mid + 1

    while l <= mid and m <= high:
        if New_list[l] <= New_list[m]:
            Sorted_list[i] = New_list[l]
            l += 1
        else:
            Sorted_list[i] = New_list[m]
            m += 1
        i += 1

    if l > mid:
        for k in range(m, high + 1):
            Sorted_list[i] = New_list[k]
            i += 1
    else:
        for k in range(l, mid + 1):
            Sorted_list[i] = New_list[k]
            i += 1

    for k in range(low, high + 1):
        New_list[k] = Sorted_list[k]

def Merge_Sort(data, low, high, Sorted_list):

    if low < high:

        mid = (low + high) // 2
        Merge_Sort(data, low, mid, Sorted_list)
        Merge_Sort(data, mid + 1, high, Sorted_list)
        Merge(low, mid, high, data, Sorted_list)


# --- QUICK SORT ---
def Partition(data, low, high):
    pivot = data[high]  # Last element as pivot
    i = low 

    for j in range(low, high):
        if data[j] <= pivot:
        
            # Swapping The Data
            temp = data[i]      
            data[i] = data[j]   
            data[j] = temp  

            i += 1
    
    # Swapping Data
    temp = data[i]
    data[i] = data[high]
    data[high] = temp

    return i 

def Quick_Sort(data, low, high):
    if low < high:
        pi = Partition(data, low, high)
        Quick_Sort(data, low, pi - 1)
        Quick_Sort(data, pi + 1, high)


def compare_sorts(test_data, label):
    # Give each algorithm an identical unsorted copy
    merge_data = test_data.copy()
    quick_data = test_data.copy()
    temp_sorted = [0] * len(merge_data)

    # Time Merge Sort
    start_m = time.perf_counter()
    Merge_Sort(merge_data, 0, len(merge_data) - 1, temp_sorted)
    merge_time = (time.perf_counter() - start_m) * 1000

    # Time Quick Sort
    start_q = time.perf_counter()
    Quick_Sort(quick_data, 0, len(quick_data) - 1)
    quick_time = (time.perf_counter() - start_q) * 1000

    print(f"--- {label} (n = {len(test_data)}) ---")
    if len(test_data) <= 30:

        print("Merge Sorted:", merge_data)
        print("Quick Sorted:", quick_data)

    print(f"Merge Sort Time: {merge_time:.6f} ms")
    print(f"Quick Sort Time: {quick_time:.6f} ms\n")


# 1. Test on your 25-element list
compare_sorts(original_list, "Original List")



