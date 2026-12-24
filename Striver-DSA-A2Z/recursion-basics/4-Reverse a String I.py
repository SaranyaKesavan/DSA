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

----------------------------------------------------------------------------------------------------

Given an input string as an array of characters, write a function that reverses the string.

Example 1:
Input : s = ["h", "e", "l", "l", "o"]

Output : ["o", "l", "l", "e", "h"]

Explanation : The given string is s = "hello" and after reversing it becomes s = "olleh".

Example 2:
Input : s = ["b", "y", "e" ]

Output : ["e", "y", "b"]

Explanation : The given string is s = "bye" and after reversing it becomes s = "eyb".

Constraints:
1 <= s.length <= 103
s consist of only lowercase and uppercase English characters.
"""


# NOTE: Leetcode already submitted using 2 pointer - optimised solution - also Main COnstriant O(1) memory, inplace swap

# recursion using 1 pointer
'''
TC: O(n)
SC/ AS: O(n) call stacks
'''
def reverse_string_II_002(s, i):
    n = len(s)
    if i >= n // 2:
        return s
    
    s[i], s[n-1-i] = s[n-1-i], s[i]

    return reverse_string_II_002(s, i+1)

# recursion using 2 pointers
'''
TC: O(n)
SC/ AS: O(n) call stacks
'''
def reverse_string_II_001(s, left, right):
    if left >= right:
        return s

    s[left],s[right] = s[right], s[left]

    return reverse_string_II_001(s, left+1, right-1)



if __name__ == "__main__":
    # n = int(input("Enter  a  Number: "))
    # nums = [5,8,1]
    s = ['s','a','r','a','n','y','a']
    # doing in place reversal
    print(reverse_string_II_001(s, left=0, right=len(s) -1))
    s = ['s','a','r','a','n','y','a']
    print(reverse_string_II_002(s, i=0))
