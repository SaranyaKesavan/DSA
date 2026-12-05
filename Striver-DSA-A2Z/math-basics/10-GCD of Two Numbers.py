"""
You are given two integers n1 and n2. You need find the Greatest Common Divisor (GCD) of the two given numbers. Return the GCD of the two numbers.

The Greatest Common Divisor (GCD) of two integers is the largest positive integer that divides both of the integers.

Example 1:
Input: n1 = 4, n2 = 6

Output: 2

Explanation: Divisors of n1 = 1, 2, 4, Divisors of n2 = 1, 2, 3, 6

Greatest Common divisor = 2.

Example 2:
Input: n1 = 9, n2 = 8

Output: 1

Explanation: Divisors of n1 = 1, 3, 9 Divisors of n2 = 1, 2, 4, 8.

Greatest Common divisor = 1.
"""


# GCD of list of K numbers
'''
Using Euclidean Algorithm

TC: O(k X log(min(nums)))
SC: O(1)

USE  GCD(a, b, c) = GCD(GCD(a, b), c))
'''
def gcd_list(nums):
    if not nums:
        return 0

    result = nums[0]
    for i in nums[1:]:
        result = gcd_002(result, i)

        if result == 1:
            return 1
    return result


# Using Euclidean Algorithm
'''
TC: O(log(min(n1, n2)))
SC: O(1)

-----------------------
Euclidean Algorithm:
-----------------------

    gcd(a,b) = gcd(b, a mod  b)


NOTE:
(In Python 3.9+, math.gcd(*nums) also accepts any number of arguments directly, e.g., math.gcd(24, 36, 48).)

'''
def gcd_002(num1, num2):
    num1 = abs(num1)
    num2 = abs(num2)

    while num2 > 0:
        num1, num2 = num2, num1 % num2

    return num1

# brute force
'''
TC: O(min(n1, n2))
SC: O(1)
'''

def gcd_001(num1, num2):
    limit  = min(num1, num2)
    for i in range(limit, 0, -1):
        if num1 % i == 0  and num2 % i == 0:
            return i
        


if __name__ == "__main__":
    num1 = int(input("Enter  a  Number1: "))
    num2 = int(input("Enter  a  Number2: "))
    print(gcd_001(num1, num2))
    print(gcd_002(num1, num2))
    nums = [24, 48, 36]
    print(gcd_list(nums))