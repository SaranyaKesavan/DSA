"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

**********
****  ****
***    ***
**      **
*        *
*        *
**      **
***    ***
****  ****
**********
Print the pattern in the function given to you.
"""

def generate_pattern(n):

    for i in range(n,0,-1):
        stars = "*" * i
        spaces = " " * (2 * (n-i))
        print(stars + spaces + stars)

    for i in range(1, n+1):
        stars = "*" * i
        spaces = " " * (2 * (n-i))
        print(stars + spaces + stars)



    
if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern(n)