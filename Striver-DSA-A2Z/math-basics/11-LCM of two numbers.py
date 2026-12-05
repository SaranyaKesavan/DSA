"""
You are given two integers n1 and n2. You need find the Lowest Common Multiple (LCM) of the two given numbers. Return the LCM of the two numbers.

The Lowest Common Multiple (LCM) of two integers is the lowest positive integer that is divisible by both the integers.

Example 1:
Input: n1 = 4, n2 = 6

Output: 12

Explanation: 4 * 3 = 12, 6 * 2 = 12.

12 is the lowest integer that is divisible both 4 and 6.

Example 2:
Input: n1 = 3, n2 = 5

Output: 15

Explanation: 3 * 5 = 15, 5 * 3 = 15.

15 is the lowest integer that is divisible both 3 and 5.
"""

# More than 2 numbers
'''
TC : O( k X log(max(n1, n2)))
SC: O(1)

NOTE: Can't use GCD method for more than 2 numbers
USE  LCM(a, b, c) = LCM(LCM(a, b), c))
'''

def lcm_list(nums):
    if not nums:
        return 0

    result = nums[0]
    for i in nums[1:]:
        result = lcm_003(result, i)

        if result == 0:
            return 0
    return result

# Using Euclidiean Algorithm (GCD Method)
'''
TC: O(log(min(n1, n2)))
SC: O(1)

Formula: 

    n1 X n2  =  gcd(n1, n2) X lcm(n1, n2)

    lcm(n1, n2) = |n1 X n2| / gcd(n1, n2)
'''

def gcd(num1, num2):
    num1 = abs(num1)
    num2 = abs(num2)

    while num2 > 0:
        num1, num2 = num2, num1 % num2

    return num1

def lcm_003(num1, num2):
    num1 =  abs(num1)
    num2 = abs(num2)

    return (num1 * num2) // gcd(num1, num2)


# Brute Force increment iteration by max(n1, n2)
'''
TC: O(min(n1, n2))
SC: O(1)
'''
def lcm_002(num1, num2):
    num1 = abs(num1)
    num2 = abs(num2)
    max_ = max(num1, num2)

    for i in range(max_, (num1 * num2) + 1, max_):
        if i % num1 == 0 and i % num2 == 0:
            return i

    # candidate = max_ 
    # while True:
    #     if max_ % num1 == 0 and max_ % num2 == 0:
    #         return candidate
    #     candidate += max_  # Jump by multiples of the larger number

# Brute Force increment iteration by 1
'''
TC: O(n1 X n2)
SC: O(1)
'''
def lcm_001(num1, num2):
    num1 = abs(num1)
    num2 = abs(num2)

    for i in range(2, (num1 * num2)+1):
        if i % num1 == 0 and i % num2 == 0:
            return i


if __name__ == "__main__":
    num1 = int(input("Enter  a  Number1: "))
    num2 = int(input("Enter  a  Number2: "))
    print(lcm_001(num1, num2))
    print(lcm_002(num1, num2))
    print(lcm_003(num1, num2))
    nums = [12, 15, 20]
    print(lcm_list(nums))