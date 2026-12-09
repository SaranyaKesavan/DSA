"""

Leetcode: 344. Reverse String
------------------------------

Write a function that reverses a string. The input string is given as an array of characters s.

You must do this by modifying the input array in-place with O(1) extra memory.

 

Example 1:

Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]
Example 2:

Input: s = ["H","a","n","n","a","h"]
Output: ["h","a","n","n","a","H"]
 

Constraints:

1 <= s.length <= 105
s[i] is a printable ascii character.
------------------------------------------------
Given a string, the task is to reverse it. The string is represented by an array of characters s.

Perform the reversal in place with O(1) extra memory.

Note: no need to return anything, modify the given list.

Example 1:
Input : s = ["h", "e" ,"l" ,"l" ,"o"]

Output : ["o", "l", "l", "e", "h"]

Explanation :

The given string is s = "hello" and after reversing it becomes s = "olleh".

Example 2:
Input : s = ["b", "y" ,"e" ]

Output : ["e", "y", "b"]

Explanation :

The given string is s = "bye" and after reversing it becomes s = "eyb".

Constraints:
1 <= s.length <= 105
s consist of only lowercase and uppercase English characters.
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
def reverse_string_II_001(s):
    left, right = 0, len(s) -1 
    while left <right:
        # NOTE:  Option 1 tuple unpacking
        s[left], s[right] = s[right], s[left]

        # NOTE: Option 2 using temp variable
        # temp = s[left]
        # s[left] = s[right]
        # s[right] = temp

        left += 1
        right  -= 1
    print(s)


if __name__ == "__main__":
    s = ["h", "e" ,"l" ,"l" ,"o"]
    print(reverse_string_II_001(s))
    # print(reverse_string_II_002(s))