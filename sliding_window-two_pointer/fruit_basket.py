'''
Fruit Basket Problem: 
each tree has fruits, you can only carry two types of fruits in your basket. 
You want to pick as many fruits as possible from the trees, but you can only pick from a contiguous section of trees.
Use the sliding window technique to find the maximum number of fruits you can collect.
TC: O(n)
SC: O(1)

Similar to longest substring without repeating characters, but here we can have at most 2 distinct characters in the window.
Treat it as longest subarray with at most 2 distinct characters.
'''
arr = [3,3,3,1,2,1,1,2,3,3,4]
k = 2

#  Brute Force Method
'''
TC: O(n^2)
SC: O(1)
'''
# max_len = 0
# for i in range(len(arr)):
#     ele = set()
#     for j in range(i, len(arr)):
#         ele.add(arr[j])
#         if len(ele) <= k:
#             max_len = max(max_len, j-i+1)
#         else:
#             break
# print(max_len)

# Optimal Solution with the secondary while loop
'''
Using Two Pointer and Sliding Window
TC: O(n)    
SC: O(1)
'''
arr = [3,3,3,1,2,1,1,2,3,3,4]
k = 2

# l = r = max_len = 0
# visited = {}
# while r < len(arr):
#     visited[arr[r]] = visited.get(arr[r], 0) + 1

#     # if arr[r] in visited:
#     #     visited[arr[r]] += 1
#     # else:
#     #     visited[arr[r]] = 1

#     while  len(visited) > k:
#         visited[arr[l]] -= 1
#         if visited[arr[l]] == 0:
#             del visited[arr[l]]
#         l += 1

#     max_len = max(max_len, r-l+1)
#     r += 1
# print(max_len)



# Optimal Solution without the secondary while loop

l = r = max_len = 0
visited = {}
while r< len(arr):
    visited[arr[r]] = visited.get(arr[r], 0) + 1

    if len(visited) > k:
        visited[arr[l]] -= 1
        if visited[arr[l]] == 0:
            del visited[arr[l]]
        l += 1

    max_len = max(max_len, r-l+1)
    r += 1
print(max_len)
