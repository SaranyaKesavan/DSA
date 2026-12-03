"""
You are given an integer n. Return the integer formed by placing the digits of n in reverse order.

LEETCODE: 
Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value to go outside the signed 32-bit integer range [-231, 231 - 1], then return 0.

Assume the environment does not allow you to store 64-bit integers (signed or unsigned).

Example 1:
Input: n = 25

Output: 52

Explanation: Reverse of 25 is 52.

Example 2:
Input: n = 123

Output: 321

Explanation: Reverse of 123 is 321.
"""

def reverse_number_leetcode_constraint(x):
    sign = -1 if x < 0 else 1
    x = abs(x)

    res = 0
    limit = 2**31 if sign == -1 else 2**31 - 1

    while x > 0:
        digit = x % 10

        if res > limit // 10 or (res == limit // 10 and digit > limit % 10):
            return 0

        res = res * 10 + digit
        x //= 10

    return res * sign

def reverse_number_001(num):
    sign = -1 if num < 0 else 1
    rev = 0
    num = abs(num)
    while num > 0:
        rev = rev * 10 + num % 10
        num //= 10
    return rev * sign


def reverse_number_002(num):
    sign = -1 if num < 0 else 1
    num = abs(num)
    return (int(str(num)[::-1]) * sign)



if __name__ == "__main__":
    num = int(input("Enter  a  Number: "))
    print(reverse_number_001(num))
    print(reverse_number_002(num))
    print(reverse_number_leetcode_constraint(num))