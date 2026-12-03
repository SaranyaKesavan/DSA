"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

A
BB
CCC
DDDD
EEEEE

Print the pattern in the function given to you.
"""


def generate_pattern(n):
    
    for i in range(n):
        row = ord('A')+i
        print(chr(row) * (i+1))
        


if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern(n)