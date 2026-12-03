"""
Problem 1: HashMap
Given an integer array nums and an integer target, return the indices of the two numbers whose sum equals target.

Assume:
- exactly one valid pair exists
- you cannot use the same element twice

Example:
    nums = [2, 7, 11, 15]
    target = 9

Expected::
    [0, 1]
"""

# Only one pair exists
nums = [2, 7, 11, 15]
target = 9

def two_sum(nums, target):
    seen = {}
    for index, num in enumerate(nums):
        diff = target - num
        if num in seen:
            return [seen[num], index]
        seen[diff] = index

# print(two_sum(nums, target))


# duplicate numbers & multiple pairs exists ;  return all pairs

def two_sum_multiple_pairs(nums, target):
    seen = {}
    result = []
    for index, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            for each_index in seen[diff]:
                result.append([each_index, index])

        seen.setdefault(num, []).append(index)

    return result

# nums = [2, 2, 7, 7]
# target = 9

# nums = [2, 2, 2, 2]
# target = 4

# print(two_sum_multiple_pairs(nums, target))

# What if I don't want index pairs? I only want unique value pairs

# nums = [2, 2, 2, 2]
# target = 4

# Works only for few cases - NOT FULLY CORRECT
def two_sum_one_unique_value_pair(nums, target):
    seen = {}
    for num in nums:
        diff  = target - num
        if num  in seen:
            return [seen[num], num]

        seen[diff] = num

# print(two_sum_one_unique_value_pair(nums, target))

# CORRECT ANSWER
def two_sum_one_unique_value_pair_2(nums, target):
    seen = set()
    for num in nums:
        diff  = target - num
        if diff  in seen:
            return [diff, num]

        seen.add(num)

# print(two_sum_one_unique_value_pair_2(nums, target))

nums = [2,7,8,9,6,3,5,4,2]
target = 9

def two_sum_all_unique_value_pair(nums, target):
    seen = set()
    result = set()
    for num in nums:
        diff  = target - num
        if diff in seen:
            pair  = tuple(sorted([num, diff]))

            if pair not in result:
                result.add(pair)
        seen.add(num)
    return [list(pair) for pair in result]

print(two_sum_all_unique_value_pair(nums, target))