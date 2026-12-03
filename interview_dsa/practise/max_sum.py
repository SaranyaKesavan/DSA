"""
Return the maximum sum of any contiguous subarray of size k.
nums = [1, 2, 3, 1, 2, 3, 4]
k = 3
o/p: 9
"""


def max_K_sum(nums, k):
    if len(nums) < k:
        raise ValueError(f"The should be of atleast {k} length !!!")
    cur_window_sum = sum(nums[:k])
    max_sum = cur_window_sum
    
    for i in range(k,  len(nums)):
        cur_window_sum += nums[i] - nums[i-k]
        max_sum = max(max_sum, cur_window_sum)
    return max_sum

nums = [1, 2, 3,10, 1, 2, 3, 4]
k = 3
print(max_K_sum(nums, k))