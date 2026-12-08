"""
Given an array of n integers, find the sum of the frequencies of the highest occurring number and lowest occurring number.

Example 1:
Input: arr = [1, 2, 2, 3, 3, 3]

Output: 4

Explanation: The highest frequency is 3 (element 3), and the lowest frequency is 1 (element 1). Their sum is 3 + 1 = 4.

Example 2:
Input: arr = [4, 4, 5, 5, 6]

Output: 3

Explanation: The highest frequency is 2 (elements 4 and 5), and the lowest frequency is 1 (element 6). Their sum is 2 + 1 = 3.

Constraints:
1 <= n <= 105
1 <= arr[i] <= 104
"""


# using conditional checks
'''
TC: O(n)
SC: O(n)
'''

def high_low_frequency_sum_002(nums):

    frequency = {}
    for i in nums:
        frequency[i] = frequency.get(i, 0) + 1
    high = 0
    low = float('inf')

    for count in frequency.values():
        if count > high:
            high = count
        
        if count < low:
            low = count

    return high + low


# using min() &  max()
'''
TC: O(n)
SC: O(n)
'''
def high_low_frequency_sum_001(nums):
    from collections import Counter
    frequency = Counter(nums)
    high = max(frequency.values())
    low = min(frequency.values())
    return high + low

if __name__ == "__main__":
    nums = [1, 2, 2, 3, 3, 3]
    # nums = [4,5, 4, 5, 6, 6]
    print(high_low_frequency_sum_001(nums))
    print(high_low_frequency_sum_002(nums))
    # print(high_low_frequency_sum_003(nums))