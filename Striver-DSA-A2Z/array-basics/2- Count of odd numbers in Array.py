"""
Given an array of n elements. The task is to return the count of the number of odd numbers in the array.

Example 1:
Input: n=5, array = [1,2,3,4,5]

Output: 3

Explanation: The three odd elements are (1,3,5).

Example 2:
Input: n=6, array = [1,2,1,1,5,1]

Output: 5

Explanation: The five odd elements are one 5 and four 1's.
"""


# Using bitwise and (&) - to avoid checking modulo condition
'''
TC: O(n)
SC: O(1)
'''

def odd_numbers_003(num):
    # count = 0
    # for i in num:
    #     count += i & 1
    # return count
    return sum(i & 1 for i in num)

# Using generators
'''
TC: O(n)
SC: O(1)

runs on in memeory without auxiliary space of O(n)
'''
def odd_numbers_002(num):
    return sum(1 for i in num if i % 2  != 0)


#  Using loop
'''
TC: O(n)
SC: O(1)
'''
def odd_numbers_001(arr):
    count = 0
    for i in arr:
        if i % 2 != 0:
            count += 1
    return count


if __name__ == "__main__":
    # num = [1,2,1,1,5,1]
    num = [1,2,3,4,5]

    print(odd_numbers_001(num))
    print(odd_numbers_002(num))
    print(odd_numbers_003(num))