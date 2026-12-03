"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

ABCDE
ABCD
ABC
AB
A

Print the pattern in the function given to you.
"""



def generate_pattern(n):
    pat = []
    row = ''
    for i in range(n):
        row += chr(ord('A')+i)
        pat.append(row)
    print("\n".join(pat[::-1]))
        


if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern(n)