"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

1        1
12      21
123    321
1234  4321
1234554321
Print the pattern in the function given to you.
"""

def generate_pattern(n):
    row = ""
    for i in range(1, n+1):
    
    # total_char =  n * 2
        spaces = " " * (2 * (n - i))
        row =  row + str(i)
        print(row + spaces + row[::-1])



if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern(n)
    # generate_pattern_with_spaces_linear(n)
    # generate_pattern_2(n)