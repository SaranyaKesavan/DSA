"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

    A
   ABA
  ABCBA
 ABCDCBA
ABCDEDCBA

fPrint the pattern in the function given to you.

"""


def generate_pattern(n):
    left  =  ''
    for i in range(n):
        spaces = " " * (n-i-1)
        left  += chr(65 + i)
        print(spaces + left + left[-2::-1])

if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern(n)