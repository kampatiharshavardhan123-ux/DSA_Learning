a.sort()  # [-2,-2,-2,-1,-1,-1,0,0,0,2,2,2,2]
i = 0
results = []

while i < len(a) - 2:
    # Skip duplicate i
    if i > 0 and a[i] == a[i-1]:
        i += 1
        continue
        
    j, k = i + 1, len(a) - 1
    
    while j < k:
        total = a[i] + a[j] + a[k]
        
        if total == 0:
            results.append(f"{a[i]},{a[j]},{a[k]}")
            
            # Skip duplicates j/k
            while j < k and a[j] == a[j+1]: j += 1
            while j < k and a[k] == a[k-1]: k -= 1
            
            j += 1
            k -= 1
        elif total < 0:
            j += 1
        else:
            k -= 1
    
    i += 1

print(results)  # ['-2,0,2', '-1,-1,2']
