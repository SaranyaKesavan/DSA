"""
You are given an integer n. You need to find all the divisors of n. Return all the divisors of n as an array or list in a sorted order.

A number which completely divides another number is called it's divisor.

Example 1:
Input: n = 6

Output = [1, 2, 3, 6]

Explanation: The divisors of 6 are 1, 2, 3, 6.

Example 2:
Input: n = 8

Output: [1, 2, 4, 8]

Explanation: The divisors of 8 are 1, 2, 4, 8.
"""

# Math using sqrt method to reduce iteration
'''
TC: O(sqrt(n))
SC: O(1)
'''
def divisors_002(num):
    # when sml and lrg combined and used a single list TC: O(sqrt(n) + d X log(d) ) ==> additional time for sorting; d-->> no of divisors
    sml = []
    lrg = []
    import math
    limit =  math.isqrt(num) + 1
    for i in range(1, limit):
        if num % i == 0:
            sml.append(i)
            
            if i != num // i:
                lrg.append(num // i)
    return sml + lrg[::-1]


# Brute Force
'''
TC: O(n)
SC: O(1)
'''
def divisors_001(num):
    result = []
    for i in range(1, num+1):
        if num % i == 0:
            result.append(i)
    return result


if __name__ == "__main__":
    num = int(input("Enter  a  Number: "))
    print(divisors_001(num))
    print(divisors_002(num))