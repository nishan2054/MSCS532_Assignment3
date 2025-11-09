def deterministic_quicksort(arr):
    """
    In-place quicksort using the first element as pivot.
    Used for empirical comparison with randomized quicksort.
    """
    if arr is None:
        return
    _qsort(arr, 0, len(arr) - 1)

def _qsort(a, low, high):
    while low < high:
        p = _partition_first(a, low, high)
        if p - 1 - low < high - (p + 1):
            _qsort(a, low, p - 1)
            low = p + 1
        else:
            _qsort(a, p + 1, high)
            high = p - 1

def _partition_first(a, low, high):
    pivot = a[low]
    i = low + 1
    for j in range(low + 1, high + 1):
        if a[j] <= pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[low], a[i - 1] = a[i - 1], a[low]
    return i - 1

if __name__ == "__main__":
    arr = [3, 5, 1, 2, 5, 7, 5, -1, 0]
    print("Original array:", arr)
    deterministic_quicksort(arr)
    print("Sorted array:", arr)
