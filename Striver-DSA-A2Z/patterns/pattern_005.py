"""
n = 5

*****
****
***
**
*

"""


def generate_pattern(n):
    for i in range(n,0,-1):
        for j in range(i, 0, -1):
            print("*", end="")
        print()

def generate_pattern_optimized(n):
    for i in range(n,0,-1):
        print("*" * i)
              
if __name__ == "__main__":
    n = int(input("Enter n value: "))
    # generate_pattern(n)
    generate_pattern_optimized(n)