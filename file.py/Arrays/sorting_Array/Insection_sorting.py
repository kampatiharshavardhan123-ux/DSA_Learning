a = [15, 14, 9, 12, 6, 8, 13]

for i in range(1, len(a)):
    key = a[i]          # element to insert
    j = i - 1           # start comparing with previous element

    # Shift all larger elements one position to the right
    while j >= 0 and a[j] > key:
        a[j + 1] = a[j]
        j -= 1

    # Insert key at its correct position
    a[j + 1] = key

print(a)
