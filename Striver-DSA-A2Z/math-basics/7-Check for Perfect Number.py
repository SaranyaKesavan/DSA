"""
Leetcode:

A perfect number is a positive integer that is equal to the sum of its positive divisors, excluding the number itself. A divisor of an integer x is an integer that can divide x evenly.

Given an integer n, return true if n is a perfect number, otherwise return false.

 

Example 1:

Input: num = 28
Output: true
Explanation: 28 = 1 + 2 + 4 + 7 + 14
1, 2, 4, 7, and 14 are all divisors of 28.
Example 2:

Input: num = 7
Output: false
 

Constraints:

1 <= num <= 108

------------------------------


You are given an integer n. You need to check if the number is a perfect number or not. Return true if it is a perfect number, otherwise, return false.

A perfect number is a number whose proper divisors (excluding the number itself) add up to the number itself.

Example 1:
Input: n = 6

Output: true

Explanation: Proper divisors of 6 are 1, 2, 3.

1 + 2 + 3 = 6.

Example 2:
Input: n = 4

Output: false

Explanation: Proper divisors of 4 are 1, 2.

1 + 2 = 3.
"""


'''
TC: O(sqrt(n))
SC: O(1)
# math.isqrt reduces the i*i computation in each iteration
'''
def perfect_number_003(num):

    if num <= 1:
        return False
    import math
    limit = math.isqrt(num) + 1

    sum_ = 1
    for i in range(2, limit):
        if num % i == 0:
            sum_ += i
            if i != num // i:
                sum_ += num //  i
    return sum_ == num

'''
TC: O(sqrt(n))
SC: O(1)
# irrespective of language
'''
def  perfect_number_002(num):
    if num <= 1:
        return False

    sum_ = 1
    i = 2
    while i * i <= num:
        if num % i == 0:
            sum_ += i
            if i != num // i:
                sum_ += num //  i
        i += 1
    return sum_ == num


# Math SOl ==>> Time Limit Exceed == in LEETCODE SUBMISSION @99999992, 99999993
'''
TC: O(n)
SC: O(1)
# Time Limit Exceed == in LEETCODE SUBMISSION @99999992, 99999993
'''
def perfect_number_001(num):
    sum_ = 0
    for i in range(1,num):
        if num % i == 0:
            sum_ += i
    return sum_ == num


if __name__ == "__main__":
    num = int(input("Enter  a  Number: "))
    print(perfect_number_001(num))
    print(perfect_number_002(num))
    print(perfect_number_003(num))