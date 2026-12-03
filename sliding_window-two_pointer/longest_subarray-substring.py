

# Question: sum of longest subarray  <= k
# k =14
k = 14
arr = [2, 5, 1, 7, 10]
max_len = 0

# #  Brute force
'''
TC: o(n2)
SC: O(1)
'''

# for i in range(len(arr)-1):
#     sub_sum = 0
#     for j in range(i, len(arr)-1):
#         sub_sum += arr[j]
#         if sub_sum <= k:
#             max_len = max(max_len, j-i+1)
#         else:
#             break

# print(max_len)

#  Better Solution
'''
TC: o(n + n) =  2n
SC: O(1)
'''

l=0
r=0
sub_sum =0

# while (r < len(arr)):
#     sub_sum += arr[r]

#     while sub_sum > k:
#         sub_sum -= arr[l]
#         l += 1

#     if sub_sum <= k:
#         max_len = max(max_len, r-l+1)
#     r +=1

# print(max_len)

#  OPtimal Solution
'''
TC: o(n) =  n
SC: O(1)
'''


while r < len(arr):
    sub_sum += arr[r]

    if sub_sum <= k:
        max_len = max(max_len, r-l+1)
    else:
        sub_sum -= arr[l]
        l += 1

    r += 1

print(max_len)