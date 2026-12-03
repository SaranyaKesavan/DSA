"""
n = 5
*
**
***
****
*****
"""

def generate_pattern(n):
    for i in range(n):
        for j in range(0, i+1):
            print("*", end="")
        print()

def generate_pattern_optimized(n):
    for i in range(1, n+1):
        print("*" * i)

if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern(n)