"""

Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

5 5 5 5 5 5 5 5 5 
5 4 4 4 4 4 4 4 5 
5 4 3 3 3 3 3 4 5 
5 4 3 2 2 2 3 4 5 
5 4 3 2 1 2 3 4 5 
5 4 3 2 2 2 3 4 5 
5 4 3 3 3 3 3 4 5 
5 4 4 4 4 4 4 4 5 
5 5 5 5 5 5 5 5 5
Print the pattern in the function given to you.
"""

# def generate_pattern(n):

#     row =""
#     for i in range(n,0,-1):
#         row += str(i)
#         rep = str(i) * ((2* (n -len(row)))-1)
        
#         print(row + rep + row[-2::-1])

#     row = ""
#     pat = []
#     for i in range(n,1,-1):
#         row += str(i)
#         rep = str(i) * ((2* (n -len(row)))-1)
        
#         pat.append(row + rep + row[::-1])        
#     print("\n".join(pat[::-1]))

def generate_pattern(n):

    row =""
    pat = []
    for i in range(n,0,-1):
        row += str(i)
        rep = str(i) * ((2* (n -len(row)))-1)
        cur = row + rep + row[-2::-1]
        pat.append(cur)
        print(cur)
    print("\n".join(pat[-2::-1]))    

    # row = ""
    # pat = []
    # for i in range(n,1,-1):
    #     row += str(i)
    #     rep = str(i) * ((2* (n -len(row)))-1)
        
    #     pat.append(row + rep + row[::-1])        
    # print("\n".join(pat[::-1]))


def generate_pattern_2(n):
    if n <= 0:
        return

    top_half = []
    prefix = []

    for i in range(n, 0, -1):
        prefix.append(str(i))
        middle_count = 2 * (i - 1) - 1
        
        if middle_count > 0:
            row = prefix + [str(i)] * middle_count + prefix[::-1]
        else:
            # Center row (i == 1): mirror without duplicating '1'
            row = prefix + prefix[-2::-1]
            
        top_half.append(" ".join(row))

    # Print top half (including center), then mirror everything above the center
    full_pattern = top_half + top_half[-2::-1]
    print("\n".join(full_pattern))


    
if __name__ == "__main__":
    n = int(input("Enter n value: "))
    generate_pattern(n)