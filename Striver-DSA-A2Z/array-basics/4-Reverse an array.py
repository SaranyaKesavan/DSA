"""
Given an array arr of n elements. The task is to reverse the given array. The reversal of array should be inplace.

Example 1:
Input: n=5, arr = [1,2,3,4,5]

Output: [5,4,3,2,1]

Explanation: The reverse of the array [1,2,3,4,5] is [5,4,3,2,1]

Example 2:
Input: n=6, arr = [1,2,1,1,5,1]

Output: [1,5,1,1,2,1]

Explanation: The reverse of the array [1,2,1,1,5,1] is [1,5,1,1,2,1].
"""

# NOTE: Inplace --> no extra memory or space to store the array /  list
# NOTE: Using Pythonic methods
'''
arr.reverse() ===>> internally uses the 2 pointers approach and works but not Slicing here cuz it creates a n new copy of the alist
arr.reverse() != arr[:: -1]
'''

# Using two Pointer Approach
'''
TC: O(n)
SC: O(1)

TC Derivation:
-------------------------------
n/2 = 1/2 · n ⇒ O(n/2) = O(n)
-------------------------------

'''

def inplace_array_reversal_001(n, num):
    left, right  = 0, n - 1

    while  left < right:
        num[left], num[right] = num[right], num[left]
        left += 1
        right -= 1
    return num


#  Using recursion -- not optimal  exactly but ionplace technically but uses auxilliaryspace of O(n)
'''
TC: O(n) time, 
AS: O(n) stack space
SC: O(1)
'''
def inplace_array_reversal_002(num, left, right):
    if left > right:
        return num

    num[left], num[right] = num[right], num[left]

    return inplace_array_reversal_002(num, left+1, right-1)






if __name__ == "__main__":
    num = [1,2,3,4,5]
    n = 5

    print(inplace_array_reversal_001(n, num))
    # NOTE: its inplace reversal so comment  prev fun before passing the same num to next fun 
    print(inplace_array_reversal_002(num, 0, n-1))