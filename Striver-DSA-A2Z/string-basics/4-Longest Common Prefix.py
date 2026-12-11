"""
Leetcode: 14. Longest Common Prefix
-------------------------------------


Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string "".

 

Example 1:

Input: strs = ["flower","flow","flight"]
Output: "fl"
Example 2:

Input: strs = ["dog","racecar","car"]
Output: ""
Explanation: There is no common prefix among the input strings.
 

Constraints:

1 <= strs.length <= 200
0 <= strs[i].length <= 200
strs[i] consists of only lowercase English letters if it is non-empty.



--------------------------------------------------------------------------

Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string "".

Example 1:
Input : str = ["flowers" , "flow" , "fly", "flight" ]

Output : "fl"

Explanation :

All strings given in array contains common prefix "fl".

Example 2:
Input : str = ["dog" , "cat" , "animal", "monkey" ]

Output : ""

Explanation :

There is no common prefix among the given strings in array.

Constraints:
1 <= str.length <= 200
1 <= str[i].length <= 200
str[i] contains only lowercase English letters.
"""




# Optimal solution --  without using sort ; using vertical scanning
'''
TC: O(n x m)
SC: O(1)
https://takeuforward.org/blogs/data-structure-and-algorithm/stacks-and-queues/longest-common-prefix-in-an-array-of-strings?source=strivers-a2z-dsa-sheet

'''

def longest_common_prefix_003(s):
    if not s:
        return ""

    first = s[0]

    for i in range(len(first)):
        for word in range(1, len(s)):
            if i >= len(s[word]) or s[word][i] != first[i]:
                return first[:i]

    return first

# Using list.sort() and lexografical dictionary sort - (how words are present in english dictionary)
'''
sorting - O(n log n)
while loop - O(m) -->  m - max characters for comparing first and last

TC: O( m . n log n)
SC: O(1)

# NOTE: list.sort() does inplace sorting so SC is O(1)
    list.sort() ==>> works only on list
'''
def longest_common_prefix_002(s):
    if not s:
        return ""
    
    s.sort()
    first = s[0]
    last = s[-1]
    length = 0

    while (length < len(first) and length < len(last) and first[length] == last[length]):
        length += 1

    return first[:length]


# Using sorted and lexografical dictionary sort - (how words are present in english dictionary)
'''
sorting - O(n log n)
while loop - O(m) -->  m - max characters for comparing first and last

TC: O( m . n log n)
SC: O(n)

# NOTE: sorted() returns a new sorted iterable so SC is O(n)
    sorted() ==>> works on any iterable like list, string, tuple, dict, set
'''
def longest_common_prefix_001(s):

    if not s: 
        return ""
    
    arr = sorted(s)

    first = arr[0]
    last = arr[-1]
    length = 0

    while (length < len(first) and length < len(last) and first[length] == last[length]):
        length += 1

    return first[ : length]





if __name__ == "__main__":
    # s = ["flower","flow","flight"]
    s = ["dog" , "cat" , "animal", "monkey" ]
    print(longest_common_prefix_001(s))
    print(longest_common_prefix_002(s))
    print(longest_common_prefix_003(s))
    # print(largest_odd_no_str_leetcode_001(s))