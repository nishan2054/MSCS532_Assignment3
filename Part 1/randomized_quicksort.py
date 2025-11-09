import random

def randomized_quicksort(arr):
    """
    In-place randomized quicksort.
    Chooses a random pivot index uniformly in each recursive call.
    """
    if arr is None:
        return
    _rand_quick(arr, 0, len(arr) - 1)

def _rand_quick(a, low, high):
    # Tail recursion optimization
    while low < high:
        pivot_index = random.randint(low, high)
        a[pivot_index], a[high] = a[high], a[pivot_index]
        p = _partition(a, low, high)
        if p - 1 - low < high - (p + 1):
            _rand_quick(a, low, p - 1)
            low = p + 1
        else:
            _rand_quick(a, p + 1, high)
            high = p - 1

def _partition(a, low, high):
    pivot = a[high]
    i = low - 1
    for j in range(low, high):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[high] = a[high], a[i + 1]
    return i + 1

if __name__ == "__main__":
    arr = [3, 5, 1, 2, 5, 7, 5, -1, 0]
    print("Original array:", arr)
    randomized_quicksort(arr)
    print("Sorted array:", arr)
