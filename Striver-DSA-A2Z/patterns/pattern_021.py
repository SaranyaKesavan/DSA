"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

*****
*   *
*   *
*   *
*****
Print the pattern in the function given to you.
"""



def generate_pattern(n):

    out = "*" * n
    print(out)
    for i in range(0, n-2):
        spaces = " " * (n-2)
        print("*" + spaces + "*")

    print(out)

def generate_pattern_2(n):
    if n <= 0:
        return
    if n == 1:
        print("*")
        return

    border = "*" * n
    middle = "*" + " " * (n - 2) + "*"

    print(border)
    for _ in range(n - 2):
        print(middle)
    print(border)
    
if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern(n)