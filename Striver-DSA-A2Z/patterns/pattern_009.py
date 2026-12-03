"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

    * 
   ***
  *****
 *******
*********
*********
 *******
  *****
   ***
    *
"""

def generate_pattern(n):
    for i in range(1, n+1):
        spaces = " " * (n - i)
        stars = "*" * (2 * i -1)
        print(spaces + stars)
    for j in range(n, 0, -1):
        spaces = " " * (n - j)
        stars = "*" * (2 * j -1)
        print(spaces + stars)
    
if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern(n)