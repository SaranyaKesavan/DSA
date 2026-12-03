"""
Find the length of the longest substring containing at most k distinct characters.
s = "eceba"
k = 2
o/p: 3 (ece)
"""

def longest_sbustring_k_distinct_chars(s, k):
    left = right = max_len = 0
    seen = set()
    seen_dict = {}
    while right < len(s):
        seen.add(s[right])
        ssen_dict[]
        
    
        if len(seen) > k:
            seen.remove(s[left])
            left += 1
            # seen = set()
        


        max_len =  max(max_len, right - left + 1)
        right += 1
    return max_len

s = "eceba"
k = 2
print(longest_sbustring_k_distinct_chars(s,k))