'''
problem: No of substrings containing all 3 characters
Given a string s consisting of only 3 characters 'a', 'b' and 'c', 
return the number of substrings containing at least one occurrence of all these characters.
Example 1:
Input: s = "abcabc"
Output: 10

'''

s = "abcabc"
#  brute force method
# counter = 0

# for i in range(len(s)):
#     sarray = set()
#     for j in range(i, len(s)):
#         sarray.add(s[j])
#         if len(sarray) == 3:
#             counter += len(s) - j
#             break
# print(counter)


# l = r = counter = 0
# sarray = set()

# while r <len(s):
#     sarray.add(s[r])
#     if len(sarray == 3):
#         counter += 1
#         l +=1

#     r += 1

#  Using Last Seen Method / Approach
'''
Works well untill the distinct characters are only 3. 
If the distinct characters are more than 3, 
then this approach is not optimal, even though TC is O(n) 
but performing min() operation increases the overhead and slows it down.

In the 3-character version, 
finding the minimum index (min(last_seen.values())) is a constant-time operation (O(1)) 
because the dictionary always has exactly 3 items.
When you scale this up to k distinct characters, 
two major bottlenecks emerge:

1. The Minimum Search Cost: 
    At every single character in the string, 
    you have to scan through the dictionary to find the smallest index. 
    Finding the minimum of k items takes O(k) time.
    
2. Total Time Complexity: 
    The overall time complexity shifts from O(n) to O(n x k). 
    If k is large (e.g., all 256 ASCII characters or thousands of Unicode characters), this approach becomes slow.
'''
# s = "abcabc"
# counter = 0
# last_seen = {'a': -1, 'b': -1, 'c': -1}
# for i in range(len(s)):
#     last_seen[s[i]] = i

#     if -1 not in last_seen.values():
#         counter += min(last_seen.values()) + 1

# print(counter)


# Sliding Window Approach

s = "abcabc"
counter = 0
hmap = {}
for r in range(len(S)):