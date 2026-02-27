def sort_colors(nums):
    """
    Sort an array containing only 0s, 1s, and 2s in a single pass.
    Dutch National Flag algorithm - O(n) time, O(1) space.
    """
    left = 0        # Points to next position for 0
    right = len(nums) - 1  # Points to next position for 2
    current = 0     # Current element being examined
    
    while current <= right:
        if nums[current] == 0:
            nums[left], nums[current] = nums[current], nums[left]
            left += 1
            current += 1
        elif nums[current] == 2:
            nums[current], nums[right] = nums[right], nums[current]
            right -= 1
        else:  # nums[current] == 1
            current += 1
    
    return nums

# Test with your example
a = [0, 1, 2, 0, 1, 2, 1, 2, 0, 0, 0, 1]
result = sort_colors(a)
print(result)  # [0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 2]
