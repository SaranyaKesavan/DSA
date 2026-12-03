'''
Problem: Find Longest substring without repeating the characters
Optimal Solution: Using two Pointers, Sliding window and hash to store the visited characters
'''

s = "cadbzabcd"


# *************** Brute Force Method ***************
#  generating all the subarrays and checking them
'''
TC: O(N^2)
SC: 
The auxiliary space complexity is O(min(n,Σ)), 
where n is the length of the string and Σ is the alphabet size.
Since the character set is bounded by standard ASCII / 26 letters, 
it is effectively O(1) auxiliary space.
'''
# max_len = 0
# for i in range(len(s)):
#     visited = set()
#     for j in range(i,len(s)):
#         if s[j] in visited:
#             break
#         max_len = max(max_len, j-i+1)
#         visited.add(s[j])

# print(max_len)

# Optimal Solution
'''
Using Two Pointer and Sliding Window and Hash table (dict)
TC: O(n)
SC:
The auxiliary space complexity is O(min(n,Σ)), 
where n is the length of the string and Σ is the alphabet size.
Since the character set is bounded by standard ASCII / 26 letters, 
it is effectively O(1) auxiliary space.
'''
# s = "cadbzabcd"
s = "abcabcbb"
l = r = max_len = 0
visited = {}
while r<len(s):
    if s[r] in visited:
        if visited[s[r]] >= l:
            l = visited[s[r]] + 1

    max_len = max(max_len, r-l+1)
    visited[s[r]] = r
    r += 1
print(max_len)