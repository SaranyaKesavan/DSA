"""

Leetcode : 242. Valid Anagram
----------------------------------

Given two strings s and t, return true if t is an anagram of s, and false otherwise.

 

Example 1:

Input: s = "anagram", t = "nagaram"

Output: true

Example 2:

Input: s = "rat", t = "car"

Output: false

 

Constraints:

1 <= s.length, t.length <= 5 * 104
s and t consist of lowercase English letters.



-------------------------------------------------------------------------------

Given two strings s and t, return true if t is an anagram of s, and false otherwise.

An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.

Example 1:
Input : s = "anagram" , t = "nagaram"

Output : true

Explanation :

We can rearrange the characters of string s to get string t as frequency of all characters from both strings is same.

Example 2:
Input : s = "dog" , t = "cat"

Output : false

Explanation :

We cannot rearrange the characters of string s to get string t as frequency of all characters from both strings is not same.

Constraints:
1 <= s.length , t.length <= 5*104
s and t consist of only lowercase English letters
"""

# Using python counter
'''
TC: O(n)
SC: O(1)
'''
def valid_anagram_005(s,t):
    if len(s) != len(t):
        return False

    from collections import Counter
    return Counter(s) == Counter(t)

# optimal using finite array length of 26
'''
TC: O(n)
SC: O(1)
'''
def valid_anagram_004(s,t):
    if len(s) != len(t):
        return False

    freq = [0] * 26
    base = ord('a') 

    # in python we can use zip and run in one loop for other languages use 2 loops but same TC
    for s_ch, t_ch in zip(s,t):
        freq[ord(s_ch) - base] += 1
        freq[ord(t_ch) - base] -= 1

    return all(count==0 for count in freq)


# optimal solution using 1 dict
'''
TC: O(n)
SC: O(1)
'''
def valid_anagram_003(s,t):
    if len(s) != len(t):
        return False

    freq = {}

    # for i in s:
    #     freq[i] = freq.get(i, 0) + 1

    # for ch in t:
    #     if ch not in freq or freq[ch] == 0:
    #         return False

    #     freq[ch] -= 1
    # return True

    # NOTE: OR
    for i in s:
        freq[i] = freq.get(i, 0) + 1

    for i in t: 
        freq[i] = freq.get(i, 0) - 1

    return all(val == 0 for val in freq.values())
        

# Optimal solution using 2 dicts
'''
TC: O(n)
SC: O(1) ==> dict lookup is O(1) SC
'''
def valid_anagram_002(s,t):
    if len(s) != len(t):
        return False

    s_freq = {}
    t_freq = {}

    for i in s:
        s_freq[i] = s_freq.get(i, 0) + 1

    for i in t:
        t_freq[i] = t_freq.get(i, 0) + 1

    for ch, count in s_freq.items():
        if t_freq.get(ch, 0) != count:
            return False

    return True


# Brute Force -Not so Optimal cuz sorting is invoilved
'''
TC: O(n log n) ==>  due to sorting
SC: O(n)
'''
def valid_anagram_001(s,t):
    if len(s) != len(t):
        return False

    return sorted(s) == sorted(t)



if __name__ == "__main__":
    s = input("Enter  a  string1: ").strip()
    t = input("Enter  a  string2: ").strip()
    print(valid_anagram_001(s,t))
    print(valid_anagram_002(s,t))
    print(valid_anagram_003(s,t))
    print(valid_anagram_004(s,t))
    print(valid_anagram_005(s,t))