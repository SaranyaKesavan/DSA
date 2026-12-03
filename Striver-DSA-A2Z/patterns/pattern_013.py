"""
Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

1 
2 3 
4 5 6 
7 8 9 10 
11 12 13 14 15

Print the pattern in the function given to you.

FLOYD'S TRIANGLE
"""

def generate_pattern(n):
    pat = []
    row = 0
    for i in range(1, n+1):
        for j in range(1, i+1):
            row += 1
            print(row, end=" ")
        print()


def generate_pattern_2(n):
    total_num =  (n * (n + 1)) // 2
    row_len = 1
    count_in_row = 0

    for i in range(1, total_num+1):
        print(i, end=" ")
        count_in_row +=1 

        if count_in_row == row_len:
            print()
            row_len += 1
            count_in_row = 0


# def generate_pattern_3(n):
#     pat = []
#     total_num =  (n * (n + 1)) // 2
#     row_len = 1
#     count_row = []

#     for i in range(1, total_num+1):
#         print(i, end=" ")
#         count_in_row +=1 

#         if count_in_row == row_len:
#             print()
#             row_len += 1
#             count_in_row = 0


def generate_pattern_3(n):
    pat = []
    current_row = []
    total_numbers = n * (n + 1) // 2
    row_len = 1

    for num in range(1, total_numbers + 1):
        current_row.append(num)
        
        if len(current_row) == row_len:
            pat.append(current_row)
            current_row = []
            row_len += 1

    return pat

if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern_2(n)