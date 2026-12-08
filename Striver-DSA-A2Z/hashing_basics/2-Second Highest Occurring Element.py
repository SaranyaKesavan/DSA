"""
Given an array of n integers, find the second most frequent element in it.

If there are multiple elements that appear second most frequent times, find the smallest of them.

If second most frequent element does not exist return -1.

Example 1:
Input: arr = [1, 2, 2, 3, 3, 3]

Output: 2

Explanation:

The number 2 appears the second most (2 times) and number 3 appears the most(3 times). 

Example 2:
Input: arr = [4, 4, 5, 5, 6, 7]

Output: 6

Explanation:

Both 6 and 7 appear second most times, but 6 is smaller.

"""
# Using bucket sort - reverse scanning; TC- O(n), SC- O(n)
# from collections import Counter

# def second_most_frequent_buckets(arr: list[int]) -> int:
#     freq = Counter(arr)

#     # buckets[f] holds all numbers that appeared exactly 'f' times
#     buckets = [[] for _ in range(len(arr) + 1)]
#     for num, count in freq.items():
#         buckets[count].append(num)

#     # Walk backwards from highest possible frequency down to 1
#     found_first = False
#     for f in range(len(arr), 0, -1):
#         if buckets[f]:
#             if not found_first:
#                 found_first = True      # Skip the highest frequency group
#             else:
#                 return min(buckets[f])  # Second-highest group -> return smallest element!

#     return -1


# Using Tuple comparison to avoid multiple if conditions
'''
TC: O(n)
SC: O(n)

--------------------------------------------
1. The Core Rule: How Python Compares Tuples
--------------------------------------------

When you ask Python if one tuple is greater than another—like (A, B) > (C, D)—Python compares them left-to-right, one slot at a time:
First, it compares the left values (A vs. C). 
If one is bigger, it stops right there and declares a winner.
Only if A == C (a tie!), it moves to the right values (B vs. D) to break the tie.

-------------------------------------
2. The Negative Number Trick (-ele)
-------------------------------------

We want higher count to win, so count goes in the left slot as-is.
For the tie-breaker, we want the smaller element to win—but > looks for the larger value. 
By negating ele (-ele), smaller numbers become larger:
    Element 4 → -4 
    Element 5 → -5
    Since -4 > -5, (2, -4) > (2, -5) is True! 
    So 4 automatically beats 5 on a tie.2. 

----------------------------------------------
3. Why It Cuts Your 4 if/elif Blocks Down to 2
----------------------------------------------

In your explicit version, you needed two if checks for 
#1 (one for strictly higher count, one for tie-breaking) and two if checks for #2:
    1. count > max1 (new #1)
    2. count == max1 and ele < firstₑle (tie for #1)
    3. count > max2 (new #2)
    4. count == max2 and ele < secₑle (tie for #2)
    
    When you bundle each element into a scorecard 
        score = (count, -ele):
        
        score > best1 handles BOTH #1 and #2 at the exact same time!
        score > best2 handles BOTH #3 and #4 at the exact same time!
'''
def second_highest_occuring_element_003(nums):
    from collections import Counter
    frequency = Counter(nums)

    best1 = (0, float("-inf"))
    best2 = (0, float("-inf"))

    for key, val in frequency.items():
        score = (val, -key)

        if score > best1:
            best2 = best1
            best1 = score
        elif score[0] < best1[0] and score > best2:
            best2 = score

    return -1 if best2[0] == 0 else -best2[1]



# using 2 variables in max1  and max2
'''
TC: O(n)
SC: O(n)
'''
def second_highest_occuring_element_002(nums):
    from collections import Counter
    frequency = Counter(nums)

    ele1 = float('inf')
    ele2 = float('inf')

    max1 = 0 
    max2 = 0


    for key, val in frequency.items():
        if val > max1:
            max2, ele2 = max1, ele1
            max1, ele1 = val, key
        elif val == max1:
            if key < ele1:
                ele1 = key
        elif val > max2:
            max2, ele2 = val, key
        elif val == max2:
            if key < ele2:
                ele2 =  key

    return -1 if max2 ==  0 else ele2


    # for i in nums:
    #     frequency[i] = frequency.get(i,0) + 1
    #     count = frequency[i]
        
    #     if count > max1 or (count == max1 and i <first_ele):
    #         max1 = count
    #         first_ele = i

    #     if max2 < count < max1 or (count == max2 and i < sec_ele)        :
    #         max2 = count
    #         sec_ele= i

    # return sec_ele



# Using python max() and Counter()
'''
TC: O(n)
SC: O(n)
'''

def second_highest_occuring_element_001(nums):
    if not nums:
        return -1

    from collections import Counter
    frequency = Counter(nums)

    max_frequency = max(frequency.values())
    sec_max = 0
    sec_ele = float('inf')

    for key, val in frequency.items():
        if sec_max < val < max_frequency or (val == sec_max and key <sec_ele):
            sec_max = val
            sec_ele = key
    return -1 if sec_max == 0 else sec_ele



        
    



if __name__ == "__main__":
    # nums = [1, 2, 2, 3, 3, 3]
    nums = [4,5, 4, 5, 6, 6,6]
    print(second_highest_occuring_element_001(nums))
    print(second_highest_occuring_element_002(nums))
    print(second_highest_occuring_element_003(nums))

