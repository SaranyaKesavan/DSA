"""
Longest substring without repeating characters
s = "abcabcbb"
O/P: 3

"pwwkew" → 3
"bbbbb"  → 1
""       → 0
"""


def longest_substring(s):
    left= right= max_len = 0
    seen = {}
    while right<len(s):
        if s[right] in seen:
            left = max(left, seen[s[right]] + 1)
        seen[s[right]] = right
        max_len = max(max_len,  right - left + 1)
        right += 1
    return max_len

all_strings = ["abcabcdbb", "pwwkew", "bbbbb", "", "abba"]
for i in all_strings:
    print(longest_substring(i))