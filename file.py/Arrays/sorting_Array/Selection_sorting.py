def sort_list(arr):
    """Sort a list in ascending order using selection‑sort style."""
    a = arr.copy()   # don't modify the original list
    n = len(a)
    for i in range(n):
        for j in range(i, n):
            if a[i] > a[j]:
                a[i], a[j] = a[j], a[i]   # swap to put smaller element at index i
    return a

# Example usage:
a = [3, 1, 7, 6, 65, 23, 34]
sorted_a = sort_list(a)
print(sorted_a)   # Output: [1, 3, 6, 7, 23, 34, 65]
