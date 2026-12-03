"""
You are given an integer n. Return the value of n! or n factorial.

Factorial of a number is the product of all positive integers less than or equal to that number.

Example 1:
Input: n = 2

Output: 2

Explanation: 2! = 1 * 2 = 2.

Example 2:
Input: n = 0

Output: 1

Explanation: 0! is defined as 1.
"""

# math SOL 
'''
TC: O(n)
SC: O(1)
'''
def factorial_of_a_number_001(x):
    if x == 0:
        return 1
    fact = 1
    for i in range(1, x+1):
        fact *= i

    return fact

def factorial_of_a_number_002(x):
    import math
    return math.factorial(x)


if __name__ == "__main__":
    num = int(input("Enter  a  Number: "))
    print(factorial_of_a_number_001(num))
    print(factorial_of_a_number_002(num))