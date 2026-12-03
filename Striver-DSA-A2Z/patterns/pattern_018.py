"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

E 
D E 
C D E 
B C D E 
A B C D E

Print the pattern in the function given to you.
"""

def generate_pattern(n):
    pat = []
    row=""

    for i in range(n-1,-1,-1):
        row += chr(65 + i)
        print(row[::-1])


if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern(n)