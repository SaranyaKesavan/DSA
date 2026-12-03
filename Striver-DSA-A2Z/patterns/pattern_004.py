"""
n=5

1
22
333
4444
55555
"""
def generate_pattern(n):
    for i in range(1, n+1):
        for j in range(1, i+1):
            print(i, end="")
        print()

def generate_pattern_optimized(n):
    for i in range(1, n+1):
        print(str(i) * i)
              
if __name__ == "__main__":
    n = int(input("Enter n value: "))
    # generate_pattern(n)
    generate_pattern_optimized(n)