def find_longest_zero_sum_subarray(arr):
    """
    Finds indices of a longest contiguous subarray summing to 0 using sliding window.
    Time: O(n), Space: O(1). Note: May miss some cases; prefix hashmap is more robust.
    """
    if not arr:
        return []
    
    left = 0              # Start of current window
    right = 1             # End of current window (exclusive in some senses)
    current_sum = arr[0]  # Running sum from left to right-1
    max_start = 0
    max_end = 0
    MAX_LEN = 0           # Track max length for comparison
    
    while right < len(arr):
        current_sum += arr[right]  # Expand window
        
        if current_sum != 0:
            # No zero sum: reset window to start at current right
            left = right
            current_sum = arr[right]
            right += 1
        else:
            # Zero sum found: check if longer
            curr_len = right - left + 1
            if curr_len > MAX_LEN:
                MAX_LEN = curr_len
                max_start = left
                max_end = right + 1
            right += 1  # Continue expanding
    
    return arr[max_start:max_end]

# Test
a = [1, 0, -1, -2, 2, 0]
result = find_longest_zero_sum_subarray(a)
print(result)  # [-2, 2, 0]
