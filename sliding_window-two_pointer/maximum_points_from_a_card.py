'''
Problem:
Maximum points you cna obtain from a cards  k=4 (max cards size) and 
cards canbe picked only at teh front or at the end not in the middleor anywhere

Technique Used: Two Pointer & sliding Window
'''

arr = [6, 2, 3, 4, 7,2, 1, 7, 1]
k = 4

#  Won't change the other values cuz int is immutable
lsum = rsum = max_sum = 0

#  Bothe has same timecomplexity O(k) but slicing usesauxiliary sapceto create new sublist so Spacecomplexitychanges to O(k) and in for loop  its O(1)
#  can use sum() with itertools like below
# sum(itertools.islice(arr, k)) -- spacecomplexity is O(1)

# lsum = sum(arr[:k])

for i in range(k):
    lsum += arr[i]

max_sum = lsum

rindex = len(arr) -1

for i in range(k-1, -1, -1):
    lsum -= arr[i]
    rsum += arr[rindex]
    rindex -= 1
    max_sum = max(max_sum, lsum + rsum)

print(max_sum)