"""
Given a non-negative integer n, return its factorial as a 64-bit integer.

For positive n, n! is the product of the integers from 1 through n. By definition, 0! = 1.

Example 1:
Input : n = 3

Output : 6

Explanation : Factorial = 1 * 2 * 3 => 6

Example 2:
Input : n = 5

Output : 120

Explanation : Factorial = 1 * 2 * 3 * 4 * 5 => 120

Constraints:
0 <= n <= 15
"""

# parameterised recursion
'''
TC: O(n)
SC / AS: O(n) - in python; O(1) in languages like C++ Tail Call Optimized - using accumulator
'''

def factorial_of_numbers_tail_call_recursion(n, fact = 1):
    if n == 0:
        return fact
    return factorial_of_numbers_tail_call_recursion(n - 1, fact * n)


# functional recursion
'''
TC: O(n)
SC / AS: O(n)
'''
def factorial_of_numbers(n):
    if n <= 1:
        return 1

    return n * factorial_of_numbers(n - 1)


if __name__ == "__main__":
    n = int(input("Enter  a  Number: "))
    print(factorial_of_numbers(n))
    print(factorial_of_numbers_tail_call_recursion(n))