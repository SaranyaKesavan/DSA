"""
You are given an integer n. You need to check whether it is an armstrong number or not. Return true if it is an armstrong number, otherwise return false.

An armstrong number is a number which is equal to the sum of the digits of the number, raised to the power of the number of digits.

Example 1:
Input: n = 153

Output: true

Explanation: Number of digits : 3.

13 + 53 + 33 = 1 + 125 + 27 = 153.

Therefore, it is an Armstrong number.

Example 2:
Input: n = 12

Output: false

Explanation: Number of digits : 2.

12 + 22 = 1 + 4 = 5.

Therefore, it is not an Armstrong number.
"""

# Math Sol
'''
TC: O(log10 (n))
SC: O(1)
'''
def armstrong_number_001(num):
    if num < 0:
        return False
    if num == 0:
        return True
    sum_ = 0
    n = num
    power = (len(str(num)))
    while num > 0:
        rem = num % 10
        sum_ += rem ** power
        num //= 10
    return n==sum_


if __name__ == "__main__":
    num = int(input("Enter  a  Number: "))
    print(armstrong_number_001(num))
    # print(factorial_of_a_number_002(num))