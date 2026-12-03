"""
n=5 

12345
1234
123
12
1

"""

def generate_pattern(n):
    for i in range(n,0,-1):
        for j in range(1, i+1):
            print(j, end="")
        print()

def generate_pattern_optimized(n):
    pat = ""
    pat_list = []
    for i in range(1,n+1):
        pat += str(i)
        pat_list.append(pat)
    print("\n".join(pat_list[::-1]))
              
if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern(n)
    print("\n --------------------------------------------------- \n")
    generate_pattern_optimized(n)