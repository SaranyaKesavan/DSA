"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

*
**
***
****
*****
****
***
**
*
"""

def generate_pattern(n):
    for i in range(1, n+1):
        print("*" * i)
    for i in range(n-1, 0, -1):
        print("*" * i)

def generate_pattern_single_loop(n):
    for i in range(1, 2*n):
        print("*" * (n - abs(n - i )))

def generate_pattern_min_write(n):
    data = ["*" * i for i in range(1, n+1)]
    print("\n".join(data + data[-2::-1]))

if __name__ == "__main__":
    n = int(input("Enter n value: "))
    # generate_pattern(n)
    # generate_pattern_single_loop(n)
    generate_pattern_min_write(n)