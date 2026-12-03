"""
input =  n
****
****
****
****

"""

def generate_pattern(n):
    for i in range(n):
        for j in range(n):
            print("*", end="")
        print()


def generate_pattern_optimized(n):
    for i in range(n):
        print("*" * n)










if __name__ == "__main__":
    n = int(input("Enter Pattern Size: "))
    # generate_pattern(n)
    generate_pattern_optimized(n)
