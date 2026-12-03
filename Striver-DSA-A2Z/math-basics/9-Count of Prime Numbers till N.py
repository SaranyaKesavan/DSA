"""
Leetcode:

Given an integer n, return the number of prime numbers that are strictly less than n.

 

Example 1:

Input: n = 10
Output: 4
Explanation: There are 4 prime numbers less than 10, they are 2, 3, 5, 7.
Example 2:

Input: n = 0
Output: 0
Example 3:

Input: n = 1
Output: 0
 

Constraints:

0 <= n <= 5 * 106

------------------------------------------

You are given an integer n. You need to find out the number of prime numbers in the range [1, n] (inclusive). Return the number of prime numbers in the range.

A prime number is a number which has no divisors except, 1 and itself.

Example 1:
Input: n = 6

Output: 3

Explanation: Prime numbers in the range [1, 6] are 2, 3, 5.

Example 2:
Input: n = 10

Output: 4

Explanation: Prime numbers in the range [1, 10] are 2, 3, 5, 7.
"""




# ********************************************************************

"""
==>> Step-by-Step Derivation of O(n log log n)

To find the time complexity, 
we simply count the total number of times the inner loop marks a multiple as False.

---------------------------------------------------
Step 1: Count the inner loop work for each prime p
---------------------------------------------------
When i = 2, the inner loop steps by 2 up to n, doing roughly n/2 operations.
When i = 3, the inner loop steps by 3 up to n, doing roughly n/3 operations.
When i = 4, isₚrime[4] is already False, so it does 0 operations.
When i = 5, the inner loop steps by 5 up to n, doing roughly n/5 operations....and so on 
for every prime p le √(n).

----------------------------------------------
Step 2: Add up all the work across all primes 
----------------------------------------------

Adding the inner-loop operations together gives:
    Total Operations ≈ n/2 + n/3 + n/5 + n/7 + n/11 + ̇.......

Factor out n:
    Total Operations ≈ n X (1/2 + 1/3 + 1/5 + 1/7 + 1/11 + ......)

-------------------------------------------------
Step 3: Evaluate the sum inside the parentheses
-------------------------------------------------

Look at the two classic series in mathematics:
    1. Sum of reciprocals of all integers up to n (the Harmonic Series):
        1/1 + 1/2 + 1/3 + 1/4 + ̇s + 1/n ≈ ln(n) ⇒ O(log n)
    
    2. Sum of reciprocals of only prime numbers up to n (proven by Euler / Mertens' Second Theorem):
        Because prime numbers become sparser and sparser as numbers grow larger 
        (roughly 1 in every ln(x) numbers around x is prime), 
        summing 1/p only over primes grows much slower than log n—specifically, 
        it grows as the logarithm of the logarithm:
        
            ∑_{p le n} 1/p ≈ ln(ln(n)) ⇒ O(log log n)

------------------------------------
Step 4: Multiply them back together
------------------------------------

Substitute O(log log n) back into our Step 2 equation:

    Total Time = n times O(log log n) = O(n log log n)
    
    Why O(n log log n) is Practically Linear (O(n))log log n grows so absurdly slowly that for almost any number 
    that fits in computer memory, 
    
    it behaves like a tiny constant:
        If n = 1,000,000 (10⁶): log₂(10⁶) ≈ 20, and log₂(20) ≈ 4.3.
        If n = 1,000,000,000 (10⁹): log₂(10⁹) ≈ 30, and log₂(30) ≈ 4.9.
        Even when n grows a thousand times larger, log log n barely moves from 4.3 to 4.9!
"""

# Math sol 003 : 
# Using Sieve of Eratosthenes
'''
TC: O(n log log(n))
SC(1)

# Using Sieve of Eratosthenes

'''
def prime_number_count_003(num): # Excluding upper bound
    if num < 2:
        return 0
    i=2
    is_prime = [1] *  num # Assuming all numbers are prime
    is_prime[0] = is_prime[1] = 0

    while i * i < num:
        if is_prime[i]:
            is_prime[i*i : num : i] = [False] * len(range(i*i , num, i)) # runs faster than for loop; here len()  executes in O(1) TC

            # for multiples_of_i in range(i * i, num, i):
            #     is_prime[multiples_of_i] = 0
        i += 1
    return sum(is_prime)


# Math sol 002 ----- # Using Sieve of Eratosthenes-------
'''
TC: O(n log log(n))
SC(1)

# Using Sieve of Eratosthenes

using python math lib to find sqrt
'''
def prime_number_count_002(num):
    
    if num < 2:
        return 0
    import math
    limit = math.isqrt(num) + 1

    is_prime = [1] * num
    is_prime[0] = is_prime[1] = 0
    for i in range(2, limit):
        if is_prime[i]:
            for multiple_of_i in range(i * i, num, i):
                is_prime[multiple_of_i] = 0
    return sum(is_prime)


# math Sol 001 -  BRUTE FORCE
'''
TC: O(n^2)
SC(1)
'''
def prime_number_count_001(num):
    count = 0
    if num <2:
        return count
    
    for i in range(2, num):
        is_prime = 1
        for j in range(2, i):
            if i % j == 0:
                is_prime = 0
                break
        if is_prime:
            count += 1
    return count

if __name__ == "__main__":
    num = int(input("Enter  a  Number: "))
    print(prime_number_count_001(num))
    print(prime_number_count_002(num))
    print(prime_number_count_003(num))