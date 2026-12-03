"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

A
AB
ABC
ABCD
ABCDE

Print the pattern in the function given to you.
"""

# def generate_pattern(n):
#     for i in range(n)    :
#         for ch in range(ord('A'), ord('A')+i+1):
#             print(chr(ch), end=" ")
#         print()


def generate_pattern(n):
    row = ''
    for i in range(n):
        row += chr(ord('A')+i)
        print(row)
        


if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern(n)
    # generate_pattern_with_spaces_linear(n)
    # generate_pattern_2(n)