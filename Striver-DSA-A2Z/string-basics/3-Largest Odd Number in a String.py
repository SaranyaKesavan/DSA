"""
Leetcode: 1903. Largest Odd Number in String
---------------------------------------------

You are given a string num, representing a large integer. Return the largest-valued odd integer (as a string) that is a non-empty substring of num, or an empty string "" if no odd integer exists.

A substring is a contiguous sequence of characters within a string.

 

Example 1:

Input: num = "52"
Output: "5"
Explanation: The only non-empty substrings are "5", "2", and "52". "5" is the only odd number.
Example 2:

Input: num = "4206"
Output: ""
Explanation: There are no odd numbers in "4206".
Example 3:

Input: num = "35427"
Output: "35427"
Explanation: "35427" is already an odd number.
 

Constraints:

1 <= num.length <= 105
num only consists of digits and does not contain any leading zeros.
 
------------------------------------


Given a string s, representing a large integer, the task is to return the largest-valued odd integer (as a string) that is a substring of the given string s.

The number returned should not have leading zero's. But the given input string may have leading zero. (If no odd number is found, then return empty string.)

Example 1:
Input : s = "5347"

Output : "5347"

Explanation :

The odd numbers formed by given strings are --> 5, 3, 53, 347, 5347.

So the largest among all the possible odd numbers for given string is 5347.

Example 2:
Input : s = "0214638"

Output : "21463"

Explanation :

The different odd numbers that can be formed by the given string are --> 1, 3, 21, 63, 463, 1463, 21463.

We cannot include 021463 as the number contains leading zero.

So largest odd number in given string is 21463.

Constraints:
1 <= s.length <= 103
'0' <= s[i] <= '9'
"""

# ****************************************************************
# NOTE : LEETCODE problem i/p doesn't contain leading zeros
# ****************************************************************

# Leetcode - using two pointers
'''
    TC: O(n) — left and right each traverse the string at most once.
    SC: O(1) — auxiliary space (excluding the output slice).


    
    Largest Odd Number in String (Two Sequential Loops)

    Why Two Sequential Loops?
    - Since more digits always create a larger positive integer, we want the longest
    valid substring (leftmost non-zero start, rightmost odd end).
    - Keeping the two scans sequential separates two independent boundaries cleanly,
    prevents out-of-bounds bugs, and makes the logic trivial to trace.

    What Each Loop Does:
    1. Left boundary (`left`): Advances forward from 0 to skip any leading `'0'`s.
    2. Right boundary (`right`): Scans backward from the end to find the first odd
    digit (`1, 3, 5, 7, 9`), since parity depends solely on the last digit.
    3. Result: Returns `s[left : right + 1]` (or `""` if `left > right`).

    Complexity:
    - TC: O(N) — `left` and `right` traverse the string at most once combined.
    - SC: O(1) — auxiliary space (excluding the returned output slice).

'''
def largest_odd_no_str_leetcode_001(s):
    left, right = 0, len(s) - 1
    
    # 1. Skip leading zeros
    while left <= right and s[left] == '0':
        left += 1

    # 2. Trim trailing even digits until hitting the rightmost odd digit
    while left <= right and s[right] not in '13579':
        right -= 1

    return s[left : right + 1]


# Using reverse for loop 
'''
TC: O(n)
SC: O(1)
'''
def largest_odd_no_str_003(s):
    for i in range(len(s) -1, -1, -1):
        if s[i] in '13579':
            return s[: i+1]
    return ""


# Using rstrip() 
'''
TC: O(n)
SC: O(1)
'''
def largest_odd_no_str_002(s):
    return s.rstrip('02468')

# Brute force
'''
TC: O(n3) -->>  cuz str is immutable and doing slicing inside inner loop make the actions to reapeat and create slices n times
SC: O(1)
'''
def largest_odd_no_str_001(s):
    ans = ''
    for i in range(len(s)):
        if s[i] =='0':
            continue
        for j in range(len(s) + 1):
            if s[j-1] in '13579':
                sub = s[i:j]
                if len(sub) > len(ans) or (len(sub) == len(ans) and sub > ans):
                    ans = sub

    return ans


if __name__ == "__main__":
    s = input("Enter  a  string: ")
    print(largest_odd_no_str_001(s))
    print(largest_odd_no_str_002(s))
    print(largest_odd_no_str_003(s))
    print(largest_odd_no_str_leetcode_001(s))
    # print(check_palindrome_leetcode_constraint_002(s))