"""
Leetcode - 796. Rotate String
------------------------------

Given two strings s and goal, return true if and only if s can become goal after some number of shifts on s.

A shift on s consists of moving the leftmost character of s to the rightmost position.

For example, if s = "abcde", then it will be "bcdea" after one shift.
 

Example 1:

Input: s = "abcde", goal = "cdeab"

Output: true

Explanation:

Rotating s to the left by 2 positions moves "ab" to the end, resulting in "cdeab", which is equal to goal.

Example 2:

Input: s = "abcde", goal = "abced"

Output: false

Explanation:

No sequence of rotations of s can produce "abced". The characters appear in a different relative order, so goal is not a rotation of s.

 

Constraints:

1 <= s.length, goal.length <= 100
s and goal consist of lowercase English letters.





-----------------------------------------------------------------------------------

Given two strings s and goal, return true if and only if s can become goal after some number of shifts on s.

A shift on s consists of moving the leftmost character of s to the rightmost position.

For example, if s = "abcde", then it will be "bcdea" after one shift.

Example 1:
Input : s = "abcde" , goal = "cdeab"

Output : true

Explanation :

After performing 2 shifts we can achieve the goal string from string s.

After first shift the string s is => bcdea

After second shift the string s is => cdeab.

Example 2:
Input : s = "abcde" , goal = "adeac"

Output : false

Explanation :

Any number of shift operations cannot convert string s to string goal.

Constraints:
1 <= s.length <= 100
1 <= goal.length <= 100
s and goal consist of only lowercase English letters.
"""


# Optimal Solution
'''
TC: O(n)
SC: O(n)

Why len(s) == len(goal) is mandatory: 
    Without it, s = "abcde" and goal = "cde" would wrongly return True 
    because "cde" is a substring of "abcdeabcde", even though "abcde" can never shrink to 3 characters.
    
Complexity:
    Time Complexity: O(n)  building s + s takes O(n) time, 
    and 
    Python's built-in in substring search uses a 
    linear-time hybrid Two-Way / Boyer-Moore-Horspool algorithm in C, running in O(n) time.
    
    Space Complexity: O(n) -  allocating s + s creates a string of length 2n.
'''
def rotate_string_003(s,goal):
    return len(goal) == len(s) and goal in s + s




# brute force with O(1) space
'''
TC: O(n ^ 2)
SC: O(1)

1. The Core Idea: 
    How (start + offset) Imagine the string s = "abcde"
    (length n = 5) written around a circular clock face with positions 0, 1, 2, 3, 4:

    -    start: Which index in s we pretend is the new beginning (i.e., after start left-shifts).

    -   offset: How many steps forward (0, 1, 2, 3, 4) we walk from start to compare against goal[0], goal[1], goal[2]....
    
    -   % n (Modulo): Whenever start + offset reaches or passes 5 (falling off theright end of s), 
        % 5 wraps the index cleanly back to the front (0, 1, 2...).

    Look at how (2 + offset) % 5 reads "abcde" starting from index 2 ('c'):
        ->  offset = 0: (2 + 0) % 5 = 2 → s[2] = 'c'
        ->  offset = 1: (2 + 1) % 5 = 3 → s[3] = 'd'
        ->  offset = 2: (2 + 2) % 5 = 4 → s[4] = 'e'
        ->  offset = 3: (2 + 3) % 5 = 5 % 5 = 0 → s[0] = 'a' (wrapped around!)
        ->  offset = 4: (2 + 4) % 5 = 6 % 5 = 1 → s[1] = 'b'
        Without creating a single new string, we just read "cdeab".

2. Step-by-Step Trace on s = "abcde", goal = "cdeab" (n = 5)
    -   start = 0 (Pretending 0 shifts → "abcde"):
        ->  offset = 0: s[(0 + 0) % 5] is s[0] ('a') vs goal[0] ('c').
        ->  'a' != 'c' → sets match = False and breaks immediately on the first character!
    -   start = 1 (Pretending 1 shift → "bcdea"):
        ->  offset = 0: s[(1 + 0) % 5] is s[1] ('b') vs goal[0] ('c').
        ->  'b' != 'c' → sets match = False and breaks immediately.
    -   start = 2 (Pretending 2 shifts → "cdeab"):
        ->  offset = 0: s[(2 + 0) % 5] = s[2] ('c') == goal[0] ('c') ̌✓        
        ->  offset = 1: s[(2 + 1) % 5] = s[3] ('d') == goal[1] ('d') ̌✓  
        ->  offset = 2: s[(2 + 2) % 5] = s[4] ('e') == goal[2] ('e') ̌✓
        ->  offset = 3: s[(2 + 3) % 5] = s[0] ('a') == goal[3] ('a') ̌✓
        ->  offset = 4: s[(2 + 4) % 5] = s[1] ('b') == goal[4] ('b') ̌✓
        ->  Inner loop finishes with match == True → immediately returns True (never even checks start = 3 or 4).

3. Why if n == 0: return True Is Needed
    When s = "" and goal = "" (n = 0), range(0) does not execute at all, 
    so the outer loop would be skipped and reach return False at the bottom unless we handle n == 0 upfront.

4. Complexity Breakdown
    -   Time Complexity: O(n²) — Outer loop tries up to n starting positions, 
        and for each starting position, the inner loop compares up to n characters. 
        (In practice, mismatches usually break early on offset = 0 or 1, 
        though adversarial strings like s = "aaaab", goal = "aaaba" still force O(n²) comparisons.)
    
    -   Space Complexity: O(1) — Only stores integer variables (n, start, offset) and a boolean (match), allocating zero extra strings or arrays.

'''
def rotate_string_002(s,goal):
    n = len(s)
    if n != len(goal):
        return False

    if n ==  0:
        return True

    for i in range(n):
        match = True
        for j in range(n):
            if s[(i + j) % n] != goal[j]:
                match = False
                break

        if match:
            return True

    return False








# Brute Force
'''
TC: O(n ^ 2)
SC: O(n)

    Because strings in Python are immutable, 
    slicing off the front character and concatenating it to the back 
    (curr = curr[1:] + curr[0]) allocates a brand-new string of length n on every iteration—
    and comparing curr == goal also scans up to $n$ characters. 
    Doing O(n) work inside a loop that runs n times 
    gives O(n^2) time and O(n) space, which is the exact textbook brute-force solution.
'''
def rotate_string_001(s,goal):
    if len(s) != len(goal):
        return False

    if s == goal:
        return True
    
    for i in range(len(s)):
        curr = s[i:] + s[:i]

        if curr == goal:
            return True

    return False

if __name__ == "__main__":
    s = input("Enter  a  string: ").strip()
    goal = input("Enter  a  goal string: ").strip()
    print(rotate_string_001(s,goal))
    print(rotate_string_002(s,goal))
    print(rotate_string_003(s,goal))