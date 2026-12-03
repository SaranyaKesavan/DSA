"""
You are given an integer n. You need to check if the number is prime or not. Return true if it is a prime number, otherwise return false.

A prime number is a number which has no divisors except 1 and itself.

Example 1:
Input: n = 5

Output: true

Explanation: The only divisors of 5 are 1 and 5 , So the number 5 is prime.

Example 2:
Input: n = 8

Output: false

Explanation: The divisors of 8 are 1, 2, 4, 8, thus it is not a prime number.
"""



# Math sol 003
'''
TC: O(sqrt(n))
SC(1)

'''
def prime_number_003(num):
    if num < 2:
        return False
    i=2
    while i * i <= num:
        if num % i == 0:
            return False
        i += 1
    return True


# Math sol 002
'''
TC: O(sqrt(n))
SC(1)
using python math lib to find sqrt
'''
def prime_number_002(num):
    if num < 2:
        return False
    import math
    limit = math.isqrt(num) + 1
    for i in range(2, limit):
        if num % i == 0:
            return False
    return True


# math Sol 001
'''
TC: O(n)
SC(1)
'''
def prime_number_001(num):
    if num <2:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False
    return True

if __name__ == "__main__":
    num = int(input("Enter  a  Number: "))
    print(prime_number_001(num))
    print(prime_number_002(num))
    print(prime_number_003(num))