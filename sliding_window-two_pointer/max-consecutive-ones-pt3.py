'''
Find maximum consecutive ones with at most k zeros can be flipped to 1

NOTE: can  be interpreted as longest substring with at most k zeros
Technique: Sliding Window and Two Pointer
TC: O(n)
SC: O(1)
'''

arr =  [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 1]
k = 2

#  Brute Force Method
'''
TC: O(n^2)
SC: O(1)
'''

# max_len = 0 
# for i in range(len(arr)):
#     zeros = 0
#     for j in range(i,len(arr)):
#         if arr[j] == 0:
#             zeros += 1

#         if zeros > k:
#             break

#         max_len = max(max_len, j-i+1)

# print(max_len)

# Optimal Solution
'''
Using Two Pointer and Sliding Window
TC: O(n) + O(n) = O(2n)
SC: O(1)
''' 

# l = r = max_len = zeros =0

# while r < len(arr):
#     if arr[r] == 0:
#         zeros += 1

#     while zeros > k:
#         if arr[l] == 0:
#             zeros -= 1
#         l += 1

#     max_len = max(max_len, r-l+1)
#     r += 1

# print(max_len)

# Further Optimal Solution [without the secondary while loop]
'''
Using Two Pointer and Sliding Window
TC: O(n)
SC: O(1)
''' 

# l = r = max_len = zeros = 0

# while r < len(arr):
#     if arr[r] == 0:
#         zeros += 1

#     if zeros <= k:
#         max_len = max(max_len, r-l+1)
#     else:
#         if arr[l] == 0:
#             zeros -= 1
#         l += 1
#     r += 1

# print(max_len)

#  Concise sliding window
'''
No change in TC just  avoids max_len, zeros and all
'''

l = 0 
for r in range(len(arr)):
    if arr[r] == 0:
      k -= 1
    if k < 0:
        if arr[l] == 0:
            k += 1
        l += 1

print(len(arr) - l)