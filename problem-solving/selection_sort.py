def selection_sort(arr):
    curr = arr[0]
    i = 0
    while i < len(arr):
        if arr[i] < curr:
            curr = arr[i]
            
   