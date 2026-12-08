# TODO: Solve leetcodeversion later not exactly the same 

"""

Leetcode:
---------------

1838. Frequency of the Most Frequent Element

The frequency of an element is the number of times it occurs in an array.

You are given an integer array nums and an integer k. In one operation, you can choose an index of nums and increment the element at that index by 1.

Return the maximum possible frequency of an element after performing at most k operations.

 

Example 1:

Input:
nums = [1, 2, 4]
k = 5

Output: 3
Explanation: Increment the first element three times and the second element two times to make nums = [4,4,4].
4 has a frequency of 3.
Example 2:

Input:
nums = [1, 4, 8, 13]
k = 5

Output: 2
Explanation: There are multiple optimal solutions:
- Increment the first element three times to make nums = [4,4,8,13]. 4 has a frequency of 2.
- Increment the second element four times to make nums = [1,8,8,13]. 8 has a frequency of 2.
- Increment the third element five times to make nums = [1,4,13,13]. 13 has a frequency of 2.
Example 3:

Input:
nums = [3, 9, 6]
k = 2

Output: 1
 

Constraints:

1 <= nums.length <= 105
1 <= nums[i] <= 105
1 <= k <= 105



----------------------------------------------------------

Given an array nums of n integers, find the most frequent element in it i.e., the element that occurs the maximum number of times. If there are multiple elements that appear a maximum number of times, find the smallest of them.

Please note that this section might seem a bit difficult without prior knowledge on what hashing is, we will soon try to add basics concepts for your ease! If you know the concepts already please go ahead to give a shot to the problem. Cheers!

Example 1:
Input: nums = [1, 2, 2, 3, 3, 3]

Output: 3

Explanation: The number 3 appears the most (3 times). It is the most frequent element.

Example 2:
Input: nums = [4, 4, 5, 5, 6]

Output: 4

Explanation: Both 4 and 5 appear twice, but 4 is smaller. So, 4 is the most frequent element.
"""



# Using 1 loop
'''
TC: O(n)
SC: O(n)
'''
def highest_occuring_element_002(nums):
    frequency = {}
    ele = float('inf') # setting to infinity cuz we are returning small value if same frequency
    max_frequency = 0
    count = 0
    for i in nums:
        frequency[i] = frequency.get(i, 0) + 1
        count = frequency[i]

        if count > max_frequency or (count == max_frequency and i < ele):
            max_frequency = count
            ele = i

    return ele




#  Using 2 sequential loops 
'''
TC: O(n)
SC: O(n)
'''
def highest_occuring_element_001(nums):
    frequency = {}
    for i in nums:
        if i not in frequency:
            frequency[i] =1
        else:
            frequency[i] += 1
        
    # NOTE: using python collections counter does the exact same  under the hood
    # from collections import Counter
    # frequency = Counter(nums)

    max_frequency = 0
    ele = float('inf')
    for key, value in frequency.items():
        if value > max_frequency or (value == max_frequency and key < ele):
            max_frequency = value
            ele = key
    return ele


if __name__ == "__main__":
    # nums = [1, 2, 2, 3, 3, 3]
    nums = [4,5, 4, 5, 5, 6]
    print(highest_occuring_element_001(nums))
    print(highest_occuring_element_002(nums))
    # print(highest_occuring_element_003(nums))