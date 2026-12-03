"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

1 
0 1 
1 0 1 
0 1 0 1 
1 0 1 0 1

Print the pattern in the function given to you.
"""


def generate_pattern(n):
    for i in range(1, n+1):
        for j in range(1,i+1):
            if (i+j) % 2 == 0:
                print(1, end=" ") 
            else:
                print(0, end=" ")

        print()


def generate_pattern_2(n):
    row = "" 
    for i in range(1, n+1):
        prefix = "0" if i%2 == 0 else "1"
        row = prefix + " " + row
        print(row)




def generate_pattern_3(n):
    i, j = 1, 1
    total_elements = n * (n + 1) // 2

    for x in range(total_elements):
        if (i+j) % 2 == 0:
            print(1, end=" ")
        else:
            print(0, end=" ")

        # Check if we reached the end of the current row
        if j == i:
            print()
            i += 1
            j = 1
        else:
            j += 1

if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern_3(n)