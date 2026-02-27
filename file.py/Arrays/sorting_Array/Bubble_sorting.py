def bubble_sort(a):
    n = len(a)
    for i in range(n, 0, -1):
        for j in range(0, i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]

# Example usage:  
a = [3, 1, 7, 6, 65, 23, 34]
bubble_sort(a)
print(a)  # [1, 3, 6, 7, 23, 34, 65]
