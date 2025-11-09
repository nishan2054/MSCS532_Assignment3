import random
import time
from randomized_quicksort import randomized_quicksort
from deterministic_quicksort import deterministic_quicksort

def generate_arrays(n):
    base = [random.randint(0, 10**6) for _ in range(n)]
    sorted_arr = sorted(base)
    rev_arr = list(reversed(sorted_arr))
    repeated_arr = [42] * n
    return (
        ("random", base),
        ("sorted", sorted_arr),
        ("reversed", rev_arr),
        ("repeated", repeated_arr),
    )

def time_sort(sort_fn, arr, repeats=3):
    total = 0.0
    for _ in range(repeats):
        data = list(arr)
        start = time.perf_counter()
        sort_fn(data)
        end = time.perf_counter()
        total += (end - start)
    return total / repeats

def main():
    sizes = [1000, 5000, 10000, 50000]
    print("n,distribution,deterministic,randomized")
    for n in sizes:
        for name, arr in generate_arrays(n):
            t_det = time_sort(deterministic_quicksort, arr)
            t_rand = time_sort(randomized_quicksort, arr)
            print(f"{n},{name},{t_det:.6f},{t_rand:.6f}")

if __name__ == "__main__":
    main()
