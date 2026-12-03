'''
Problem: Longest Substring with At Most K Distinct Characters
Given a string s and an integer k, return the length of the longest substring of s that contains at most k distinct characters.
Example 1:  
Input: s = "eceba", k = 2
Output: 3
Explanation: The substring is "ece" with length 3.  
Example 2:
Input: s = "aa", k = 1
Output: 2

Similar to the fruit basket problem, but here we can have at most k distinct characters in the window.
'''



arr =  "rooorr"
k = 2
# o/p: 5

# Optimal Solution without the secondary while loop 
# NOTE: same can be done using secondary while loop
'''
TC: O(n)
SC: O(1)
'''
l = r = max_len = 0
visited = {}
while r < len(arr):
    visited[arr[r]] = visited.get(arr[r], 0) + 1

    if len(visited) > k:
        visited[arr[l]] -= 1
        if visited[arr[l]] == 0:
            del visited[arr[l]]
        l += 1

    max_len = max(max_len, r-l+1)
    r += 1
print(max_len)

