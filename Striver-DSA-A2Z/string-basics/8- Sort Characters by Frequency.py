"""
leetcode: 451. Sort Characters By Frequency
------------------------------------------------

Given a string s, sort it in decreasing order based on the frequency of the characters. The frequency of a character is the number of times it appears in the string.

Return the sorted string. If there are multiple answers, return any of them.

 

Example 1:

Input: s = "tree"
Output: "eert"
Explanation: 'e' appears twice while 'r' and 't' both appear once.
So 'e' must appear before both 'r' and 't'. Therefore "eetr" is also a valid answer.
Example 2:

Input: s = "cccaaa"
Output: "aaaccc"
Explanation: Both 'c' and 'a' appear three times, so both "cccaaa" and "aaaccc" are valid answers.
Note that "cacaca" is incorrect, as the same characters must be together.
Example 3:

Input: s = "Aabb"
Output: "bbAa"
Explanation: "bbaA" is also a valid answer, but "Aabb" is incorrect.
Note that 'A' and 'a' are treated as two different characters.
 

Constraints:

1 <= s.length <= 5 * 105
s consists of uppercase and lowercase English letters and digits.

----------------------------------------------------------------------------------------------------

You are given a string s. Return the array of unique characters, sorted by highest to lowest occurring characters.

If two or more characters have same frequency then arrange them in alphabetic order.

Example 1:
Input : s = "tree"

Output : ['e', 'r', 't' ]

Explanation :

The occurrences of each character are as shown below :

e --> 2

r --> 1

t --> 1.

The r and t have same occurrences , so we arrange them by alphabetic order.

Example 2:
Input : s = "raaaajj"

Output : ['a' , 'j', 'r' ]

Explanation :

The occurrences of each character are as shown below :

a --> 4

j --> 2

r --> 1

Constraints:
1 <= s.length <= 105
s consist of only lowercase English characters.
"""


# ********************************************************************
# NOTE: For Leetcode variant
# ********************************************************************


# Using counter +  reverse bucket sort
'''
TC: O(n) strictly linear—no sorting at all.
SC: O(n) for buckets and output list.

NOTE: Strict $O(n)$ Even for Arbitrary Unicode
'''
def sort_char_by_freq_leetcode_006(s):
    from collections import Counter
    freq = Counter(s)
    n = len(s)

    buckets = [[] for _ in range(n+1)]

    for ch, count in freq.items():
        buckets[count].append(ch)

    result = []
    for f in range(n, 0, -1):
        for ch in buckets[f]:
            result.append(ch * f)

    return "".join(result)

# using Counter + most_common + join()
# NOTE: ==> faster for cometitive coding due to c execution internally
def sort_char_by_freq_leetcode_005(s):
    from collections import Counter
    # 1. Counter(s) counts all characters in C -> O(n)
    # 2. .most_common() sorts (char, count) pairs by count descending in C -> O(k log k)
    # 3. "".join(...) builds the final string in a single C allocation -> O(n)
    return "".join(ch * count for ch, count in Counter(s).most_common())

# Using Counter + sorted() + "".join() 
# NOTE: ==> faster for cometitive coding due to c execution internally 
'''
TC: O(n + k log k) -> O(n) for fixed alphabets.
SC: O(n) to build the output string.

NOTE: Repeats each character according to its frequency and returns a single string ("tree" $\rightarrow$ "eert" or "eetr").
'''
def sort_char_by_freq_leetcode_004(s):
    from collections import Counter

    freq = Counter(s)

    sorted_chars = sorted(freq.keys(), key=lambda ch: (-freq[ch], ch))
    return "".join(ch * freq[ch] for ch in sorted_chars)


# ********************************************************************
# NOTE: For striver variant
# ********************************************************************

# Fixed 26-Slot Array (Striver's Array / Zero-Hashing Variant)
'''
TC: O(n + 26 log 26) -> O(n).
SC: O(1) — fixed 26-element array regardless of string length.

NOTE: Useful when input is guaranteed to be lowercase 'a'..'z' and you want to avoid hash map overhead.
'''
def sort_char_by_freq_striver_003(s):

    counts = [0] * 26
    base = ord('a')

    for ch in s:
        counts[ord(ch) - base] += 1

    present = [(counts[i], chr(base + i)) for i in range(26) if counts[i] > 0]

    present.sort(key=lambda item: (-item[0], item[1]))

    return [ch for  _, ch in present]


# Using counter + reverse bucket sort -- optimal
'''
TC: O(n + k log k) -> O(n) for fixed alphabets.
SC: O(n) for the n + 1 buckets.
'''
def sort_char_by_freq_striver_002(s):
    from collections import Counter

    freq = Counter(s)
    n = len(s)
    
    buckets = [[] for _ in range(n+1)]

    for ch, count in freq.items():
        buckets[count].append(ch)

    result = []
    for i in range(n, 0, -1):
        if buckets[i]:
            result.extend(sorted(buckets[i])) # Sort only tied characters in this bucket

    return result


# Using Counter + sorted() with Tuple lambda
''''
TC: O(n + k log k) -> O(n) for fixed alphabets (k <= 26 or 128).
SC: O(k) -> O(1) bounded space for fixed alphabets.
'''
def sort_char_by_freq_striver_001(s):
    from collections import Counter

    freq = Counter(s)
    # Primary sort: frequency descending (-freq[ch])
    # Tie-breaker: character ascending (ch)
    return sorted(freq.keys(), key=lambda ch: (-freq[ch], ch))




if __name__ == "__main__":
    s = input("Enter  a  string: ").strip()

    print(sort_char_by_freq_striver_001(s))
    print(sort_char_by_freq_striver_002(s))
    print(sort_char_by_freq_striver_003(s))
    print(sort_char_by_freq_leetcode_004(s))
    print(sort_char_by_freq_leetcode_005(s))
    print(sort_char_by_freq_leetcode_005(s))