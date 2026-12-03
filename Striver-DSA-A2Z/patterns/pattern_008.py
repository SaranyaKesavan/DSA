"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

*********
 *******
  *****
   ***
    *
"""


def generate_pattern(n):
    for i in range(n, 0, -1):
        spaces = " " * (n - i)
        stars = "*" * (2 * i -1)
        print(spaces + stars )

def generate_pattern_2(n):
    width = 2 * (n - 1)
    for i in range(n, 0, -1):
        stars = "*" * (2 * i -1)
        print(stars.center(width))

if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern_2(n)
    # generate_pattern_with_spaces_linear(n)