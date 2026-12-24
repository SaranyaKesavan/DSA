"""
Given an array nums, find the sum of elements of array using recursion.

Example 1:
Input : nums = [1, 2, 3]

Output : 6

Explanation : The sum of elements of array is 1 + 2 + 3 => 6.

Example 2:
Input : nums = [5, 8, 1]

Output : 14

Explanation : The sum of elements of array is 5 + 8 + 1 => 14.

Constraints:
1 <= n <= 100
0 <= nums[i] <= 100
"""

# Optimized Solution - using s extra variable to measure length of arr
'''
TC: O(n)
SC: O(n)
'''

def sum_of_array_elements_II_tail_call_recursion_003(nums, i=0, sum_=0):
   if i == len(nums):
       return 0
   
   return sum_of_array_elements_II_tail_call_recursion_003(nums[i+1:], i+1, sum_ + nums[i])


def sum_of_array_elements_II_003(nums, i=0):
    if i == len(nums):
        return 0

    return nums[i] + sum_of_array_elements_II_003(nums[i+1:], i+1)
    



# *****************************************************************************************************
'''
NOTE: DON'T use For loop increases TC and SC to O(n^2) and it runs only one iteration everytime

NOTE: Same with slicing works for small length of nums but slicing modifies and creates a new list everytime
leading to TC & SC : O(n^2)

TC: O(n^2)
SC: O(n^2)
'''
# *****************************************************************************************************


def sum_of_array_elements_II_tail_call_recursion_002(nums, sum_=0):
    if not nums:
        return sum_
    return sum_of_array_elements_II_tail_call_recursion_002(nums[1:], sum_ + nums[0])


def sum_of_array_elements_II_002(nums):
    if not nums:
        return 0
    return nums[0] + sum_of_array_elements_II_002(nums[1:]) 

# -----------------------------------------------------------------------------------------------------
def sum_of_array_elements_II_tail_call_recursion_001(nums, sum_=0):
    if not nums:
        return sum_
    for i in range(len(nums)):
        return sum_of_array_elements_II_tail_call_recursion_001(nums[i+1:], sum_ + nums[i])


def sum_of_array_elements_II_001(nums):
    if not nums:
        return 0
    for i in range(len(nums)):
        return nums[i] + sum_of_array_elements_II_001(nums[i+1:]) 
    
# *****************************************************************************************************

if __name__ == "__main__":
    # n = int(input("Enter  a  Number: "))
    # nums = [5,8,1]
    nums = [1, 2, 3]
    
    print(sum_of_array_elements_II_002(nums))
    print(sum_of_array_elements_II_tail_call_recursion_002(nums))
    print(sum_of_array_elements_II_001(nums))
    print(sum_of_array_elements_II_tail_call_recursion_001(nums))

    # OPtimized solution
    print(sum_of_array_elements_II_002(nums))
    print(sum_of_array_elements_II_tail_call_recursion_002(nums))
    