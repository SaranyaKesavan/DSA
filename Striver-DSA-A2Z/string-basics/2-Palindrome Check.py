"""
leetcode: 125. Valid Palindrome
--------------------------------

A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string s, return true if it is a palindrome, or false otherwise.

 

Example 1:

Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.
Example 2:

Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.
Example 3:

Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.
 

Constraints:

1 <= s.length <= 2 * 105
s consists only of printable ASCII characters.
 

---------------------------------------------------


You are given a string s. Return true if the string is palindrome, otherwise false.

A string is called palindrome if it reads the same forward and backward.

Example 1:
Input : s = "hannah"

Output : true

Explanation :

The given string when read backward is -> "hannah", which is same as when read forward.

Hence answer is true.

Example 2:
Input : s = "aabbaaa"

Output : false

Explanation :

The given string when read backward is -> "aaabbaa", which is not same as when read forward.

Hence answer is false.

Constraints:
1 <= s.length <= 105
s consist of only uppercase and lowercase English characters.
"""

# Using Two pointer
'''
TC: O(n)
AS: O(1)
SC: O(1)

Two Pointers on original string (`isalnum()` + `.lower()`):
   - TC: O(N) | SC: O(1) (no extra string copies; exits early on first mismatch).
   - WHEN TO USE: Default for DSA & technical interviews (optimal space + language-agnostic).
'''
def check_palindrome_leetcode_constraint_002(s):
    left, right = 0, len(s) - 1

    while left < right:
        while left < right and not s[left].isalnum():
            left += 1

        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1
    return True

# Using String  Translate table
'''
TC: O(n)
SC: O(n)
AS: O(n)

`s.translate(tbl).lower()` + `[::-1]`:
   - TC: O(N) | SC: O(N) (allocates 3 intermediate strings of size <= N in RAM).
   - WHEN TO USE: Real-world Python scripts where C-level speed beats memory limits.
   - CAVEAT: Blacklisting `punctuation + whitespace` misses non-ASCII symbols (e.g., '©');
     whitelisting via `ch.isalnum()` is strictly safer for arbitrary Unicode input.
'''
def check_palindrome_leetcode_constraint_001(s):
    import string
    tbl: dict[int, None] = {ord(i) : None for i in string.punctuation + string.whitespace}

    clean = s.translate(tbl).lower()
    return clean == clean[::-1]




# Using two pointer
'''
TC: O(n)
SC: O(1)

Space Complexity Note — s.lower() vs s[left].lower():
    - s = s.lower() (before loop): Allocates a brand-new copy of all N characters in RAM -> O(N) space.
    - s[left].lower() (inside loop): Allocates two temporary 1-char strings per step that are immediately discarded -> O(1) peak space.

'''
def check_palindrome_002(s):
    left, right = 0, len(s) - 1
    while left < right:
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


# Using Python string slicing or reversed() with join
def check_palindrome_001(s):
    s = s.lower()
    return s == s[::-1]
    # return s == "".join(reversed(s))


if __name__ == "__main__":
    s = input("Enter  a  string: ")
    # s = "A man, a plan, a canal: Panama"
    # s = "race a car"
    s = " "
    print(check_palindrome_001(s))
    print(check_palindrome_002(s))
    print(check_palindrome_leetcode_constraint_001(s))
    print(check_palindrome_leetcode_constraint_002(s))