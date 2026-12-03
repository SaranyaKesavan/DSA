"""
Given an integer x, return true if x is a palindrome, and false otherwise.

 

Example 1:

Input: x = 121
Output: true
Explanation: 121 reads as 121 from left to right and from right to left.
Example 2:

Input: x = -121
Output: false
Explanation: From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.
Example 3:

Input: x = 10
Output: false
Explanation: Reads 01 from right to left. Therefore it is not a palindrome.


You are given an integer n. You need to check whether the number is a palindrome number or not. Return true if it's a palindrome number, otherwise return false.

A palindrome number is a number which reads the same both left to right and right to left.

Example 1:
Input: n = 121

Output: true

Explanation: When read from left to right : 121.

When read from right to left : 121.

Example 2:
Input: n = 123

Output: false

Explanation: When read from left to right : 123.

When read from right to left : 321.
"""
def palindrome_number_001(n):
    rev = 0
    org = x
    if x < 0:
        return False
    x = abs(x)
    
    while x > 0:
        rev =  rev * 10 + x % 10
        x //= 10
    return rev == org

def palindrome_number_002(n):
    return str(n) == str(n)[::-1]

if __name__ == "__main__":
    num = int(input("Enter  a  Number: "))
    print(palindrome_number_001(num))
    print(palindrome_number_002(num))