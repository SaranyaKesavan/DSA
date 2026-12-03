"""
n=5

1
12
123
1234
12345
"""


# Brute Force: O(n2)
def generate_pattern(n):
    for i in range(n):
        for j in range(i+1):
            print(j+1, end="")
        print()

    
# OPtion 1: O(n2) -->> using strings
def generate_pattern_optimized_001(n):
    pat = ""
    for i in range(1,n+1):
        pat += str(i)
        print(pat)

# OPtion 2: O(n2) --> using single print call
def generate_pattern_optimized_002(n):
    pat = []
    row = ""
    for i in range(1, n+1): # ---->> O(n)
        row += str(i) # ----->> O(n2) string is immutable so each iteration 1+2+3+...i n(n+1)/2 = n2
        pat.append(row)
    print("\n".join(pat))


def generate_pattern_optimized_003(n):
    from itertools import accumulate
    print("\n".join(accumulate(str(i) for i in range(1, n+1))))

if __name__ == "__main__":
    n = int(input("Enter n value: "))
    # generate_pattern(n)
    # generate_pattern_optimized_001(n)
    generate_pattern_optimized_002(n)
    generate_pattern_optimized_003(n)