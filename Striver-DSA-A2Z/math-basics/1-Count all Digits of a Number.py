"""
You are given an integer n. You need to return the number of digits in the number.

The number will have no leading zeroes, except when the number is 0 itself.

Example 1:
Input: n = 4

Output: 1

Explanation: There is only 1 digit in 4.

Example 2:
Input: n = 14

Output: 2

Explanation: There are 2 digits in 14.
"""


# sol 001
'''
TC: O(log 10 (n))
SC: O(1)
'''
def count_digits_001(num):
    count = 0
    if num != 0:
        while num > 0:
            num //= 10
            count += 1
    return count

# Sol 002
'''
TC: O(1)
SC: O(1)
'''
def count_digits_002(num):
    import math
    return (int(math.log(num, 10)) + 1)


if __name__ == "__main__":
    num = int(input("Enter  a  Number: "))
    print(count_digits_001(num))
    print(count_digits_002(num))
    