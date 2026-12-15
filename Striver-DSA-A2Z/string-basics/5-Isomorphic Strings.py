"""

Leetcode: 205. Isomorphic Strings
-----------------------------------
Given two strings s and t, determine if they are isomorphic.

Two strings s and t are isomorphic if the characters in s can be replaced to get t.

All occurrences of a character must be replaced with another character while preserving the order of characters. No two characters may map to the same character, but a character may map to itself.

 

Example 1:

Input: s = "egg", t = "add"

Output: true

Explanation:

The strings s and t can be made identical by:

Mapping 'e' to 'a'.
Mapping 'g' to 'd'.
Example 2:

Input: s = "f11", t = "b23"

Output: false

Explanation:

The strings s and t can not be made identical as '1' needs to be mapped to both '2' and '3'.

Example 3:

Input: s = "paper", t = "title"

Output: true

 

Constraints:

1 <= s.length <= 5 * 104
t.length == s.length
s and t consist of any valid ascii character.



------------------------------------------------------------------

Given two strings s and t, determine if they are isomorphic. Two strings s and t are isomorphic if the characters in s can be replaced to get t.

All occurrences of a character must be replaced with another character while preserving the order of characters. No two characters may map to the same character, but a character may map to itself.

Example 1:
Input : s = "egg" , t = "add"

Output : true

Explanation :

The 'e' in string s can be replaced with 'a' of string t.

The 'g' in string s can be replaced with 'd' of t.

Hence all characters in s can be replaced to get t.

Example 2:
Input : s = "apple" , t = "bbnbm"

Output : false

Explanation :

Strings are matched index by index.

At index 0, 'a' maps to 'b'.

At index 1, 'p' also maps to 'b'.

This is invalid because two different characters (a and p) cannot map to the same character (b) in a one-to-one mapping.

Therefore, no valid mapping exists and the output is false.

Example 3:
Input : s = "paper" , t = "title"

Output:
true

Constraints:
1 <= s.length <= 103
s.length == t.length
s and t consist of only lowercase English letters.

"""

# Using last seen index arrays
'''
TC: O(n)
SC: O(1)
    Isomorphic Strings — Last-Seen Index Arrays (`last_s[ord(s[i])] == last_t[ord(t[i])]`)

    How It Works:
    - Uses two 128-length ASCII arrays (`last_s`, `last_t`) initialized to `0` ("never seen").
    - Uses 1-based indexing (`start=1`) so position `0` stays reserved for unseen characters.
    - At each step `i`, checks if `s[i]` and `t[i]` were last seen at the exact same position.
    If their timestamps don't match, the structural mapping is broken -> return False.
    - Updates both characters' last-seen positions to `i`.

    Quick Examples:
    - `s = "egg", t = "add"` -> both `'g'` and `'d'` were last seen at step 2 -> True
    - `s = "egg", t = "adi"` -> at step 3, `'g'` was seen at 2 while `'i'` is 0 (unseen) -> False

    Complexity:
    - TC: O(N) — single pass over both strings with O(1) direct array indexing (no hashing).
    - SC: O(1) — two fixed arrays of size 128 regardless of input length.
'''
def isomorphic_strings_003(s,t):
    if len(s) != len(t):
        return False

    s_arr = [0] * 128
    t_arr = [0] * 128

    for i, (s_chr, t_chr) in enumerate(zip(s,t), start=1):
        s_chr_code, t_chr_code = ord(s_chr), ord(t_chr)
        if s_arr[s_chr_code] != t_arr[t_chr_code]:
            return False
        
        s_arr[s_chr_code] = i
        t_arr[t_chr_code] = i

    return True

#  Single line operation without using 2 dict
'''
TC: O(n)
SC: O(1)

runs bit faster in real life cuz the code actually runs in c internal python


    Isomorphic Strings — Set + Zip One-Liner (`len(set(zip(s, t))) == len(set(s)) == len(set(t))`)

        How It Works:
            - `zip(s, t)` pairs characters at the same index: `(s[i], t[i])`.
            - `set(...)` removes duplicates, keeping only unique items.
            - For a strict 1-to-1 character mapping (bijection), every unique character in `s`
            must map to one and only one unique character in `t`.
            - Therefore, the count of unique `(s[i], t[i])` pairs must equal both the count
            of unique characters in `s` and the count of unique characters in `t`.

        Quick Examples:
            - `s = "egg", t = "add"` -> pairs `{('e','a'), ('g','d')}` (2) == `{'e','g'}` (2) == `{'a','d'}` (2) -> True
            - `s = "egg", t = "adi"` -> pairs `{('e','a'), ('g','d'), ('g','i')}` (3) != `{'e','g'}` (2) -> False (1-to-many)
            - `s = "ab",  t = "aa"`  -> pairs `{('a','a'), ('b','a')}` (2) != `{'a'}` (1) -> False (many-to-1)

        Complexity: 
            - TC: O(N) — scans both strings once to build the sets.
            - SC: O(1) — auxiliary space bounded by the fixed character set (e.g., 128 ASCII).

'''
def isomorphic_strings_002(s,t):
    # NOTE: for leetcode --> 205 extra  len(s) == len(t) not required cuz tehy expilicitly mention s and t are of same length
    # return len(set(zip(s,t))) == len(set(s)) == len(set(t))
    return len(s) == len(t) and len(set(zip(s,t))) == len(set(s)) == len(set(t))


# Using 2 dicts to check mapping and positional values
'''
TC: O(n)
SC: O(1)
'''
def isomorphic_strings_001(s,t):
    if len(s) != len(t):
        return False

    s2t = {}
    t2s = {}

    for i, j in zip(s,t):
        if i in s2t and s2t[i] != j:
            return False

        if j in t2s and t2s[j] != i:
            return False

        s2t[i] = j
        t2s[j] = i
    return True


if __name__ == "__main__":
    s = input("Enter  a  string1: ").strip()
    t = input("Enter  a  string2: ").strip()
    print(isomorphic_strings_001(s,t))
    print(isomorphic_strings_002(s,t))
    print(isomorphic_strings_003(s,t))