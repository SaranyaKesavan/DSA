"""
Given an integer N, return the sum of first N natural numbers. Try to solve this using recursion.

Example 1:
Input : N = 4

Output : 10

Explanation : first four natural numbers are 1, 2, 3, 4.

Sum is 1 + 2 + 3 + 4 => 10.

Example 2:
Input : N = 2

Output : 3

Explanation : first two natural numbers are 1, 2.

Sum is 1 + 2 => 3.

Example 3:
Input : N = 10

Output:
55

Constraints:
1 <= N <= 103

"""

# ****************************************************************************************
# NOTE: head vs Tail recursion 
# ****************************************************************************************



'''
Sum of First N Natural Numbers — Recursion vs. Tail Recursion vs. Formula

1. Current Approach (Functional Recursion):
   - Computes `n + f(n - 1)`. Waits for the recursive call to return before adding `n`.
   - Builds N stack frames on the call stack (TC: O(n), SC: O(n)).
   - Tip: Since constraint is 1 <= N <= 10^3, base case `if n <= 1: return n` saves 1 call.

2. Tail Recursion (with accumulator `total=0`):
   - `return f(n - 1, total + n)` — passes running sum forward so no work remains after returning.
   - In languages with Tail Call Optimization (TCO) like C++, Scheme, or Scala, the compiler
     reuses a single stack frame -> drops auxiliary space to O(1).
   - IN PYTHON: Python intentionally does NOT support TCO, so it still uses O(n) stack space
     and hits RecursionError around N ~ 1000. Great concept, no runtime gain in Python.

3. Optimal Non-Recursive (Gauss Formula):
   - `n * (n + 1) // 2` -> No loops or recursion needed.

Complexity Comparison:

|-----------------------------|------|---------------------------------------|--------------------------------------------|
| Approach                    | Time | Auxiliary Space                       | Notes                                      |
|-----------------------------|------|---------------------------------------|--------------------------------------------|
| Functional Recursion (Yours)| O(n) | O(n)                                  | Standard answer when recursion is required |
| Tail Recursion (Accumulator)| O(n) | O(n) in Python (O(1) w/ C++ TCO)      | Good DSA concept; no memory gain in Python |
| Math Formula `n*(n+1)//2`   | O(1) | O(1)                                  | Theoretically optimal (skip recursion)     |
|-----------------------------|------|---------------------------------------|--------------------------------------------|

'''


def sum_of_first_n_numbers_tail_call_recursion(n, total=0):

    if n == 0:
        return total

    return sum_of_first_n_numbers_tail_call_recursion(n-1, total + n)

# method 001
'''
TC: O(n)
AC: O(n)
'''
def sum_of_first_n_numbers(n):

    if n <= 1:
        return n

    return n + sum_of_first_n_numbers(n-1)


if __name__ == "__main__":
    n = int(input("Enter  a  Number: "))
    print(sum_of_first_n_numbers(n))
    print(sum_of_first_n_numbers_tail_call_recursion(n))