"""
You are given an integer n. Return the largest digit present in the number.

Example 1:
Input: n = 25

Output: 5

Explanation: The largest digit in 25 is 5.

Example 2:
Input: n = 99

Output: 9

Explanation: The largest digit in 99 is 9.
"""

# TC: O(log 10 (n))
def largest_digit_001(x):
    x = abs(x)
    max_d = 0
    while x > 0:
        rem = x % 10
        max_d = max(max_d, rem)
        if max_d == 9:
            break
        x //= 10
    return max_d

# TC: O(log 10 (n))
def largest_digit_002(x):
    return int(max(str(abs(x))))

if __name__ == "__main__":
    num = int(input("Enter  a  Number: "))
    print(largest_digit_001(num))
    print(largest_digit_002(num))