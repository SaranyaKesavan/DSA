# Using python 3.14 

from collections import Counter

# Creating Counter from a list  (sequence of items)
print(Counter(['B','B','A','B','C','A','B','B','A','C']))
a = Counter(['B','B','A','B','C','A','B','B','A','C'])
print(a['B'])

for key, value in a.items():
    print(f"{key}: {value}")


# Creating a Counter form a dictionary
print(Counter({'A':3, 'B':5, 'C':9}))

print(Counter(A=3, B=5, C=7))


# ===========================================
#  Tally occurances of words in a list
cnt = Counter()
words1 = ['red', 'blue', 'red', 'green', 'blue', 'blue']
for word in ['red', 'blue', 'red', 'green', 'blue', 'blue']:
    cnt[word] += 1

print(cnt)
print(Counter(words1))

# Find teh ten most common words in Hamlet

import re
words = re.findall(r"\w+", open(r'C:\Users\Saranya\Documents\PlayGround\DSA\Python Collection Module\rsrc\hamlet.txt').read().lower())
# print(words) # stores  as list
common_words = Counter(words).most_common(5)
print(common_words)

print(Counter(words1).most_common(2))



# Elements are counted from an iterable or initialized from another mapping  (or counter):

#  a new, empty Counter
c1 = Counter()
print(c1)

#  a new counter from an iterable
c2  = Counter('gallahad')
print(c2)

# a new counter from a mapping
c3 = Counter({'red':4, 'blue':2})
print(c3)

# a new counter from a keyword args
c4 = Counter(cats=4, dogs=8)
print(c4)

# Counter objects have a dictionary interface except that they return a zero count for missing items instead of raising a KeyError:
c5 = Counter(['eggs', 'ham'])
print(c5)
# count of a missing element is zero
print(c5['bacon']) # o/p: 0
print(c5)
#  setting a count to zero doesn't remove an element from a counter. User 'del' to remove it entirely:

c5['sausage'] = 0 # counter entry with a zero count
print(c5)
del c5['sausage']  # del actually removes the entry
print(c5)
del c5['saranya'] # throws key error in python 3.13 and below
print(c5)

# Counter objects support additional methods beyond those available for all dictionaries:

# elements()
'''
Return an iterator over elements repeating each as many times as its count. 
Elements are returned in the order first encountered. 
If an element’s count is less than one, elements() will ignore it.
'''
c6 = Counter(a=4, b=2, c=0, d=-2)
print(c6.elements())
# While .elements() ignores any count $< 1$ (treating both zero and negatives as having no items to repeat), they behave differently across other operations:
print(sorted(c6.elements()))
for i in c6.elements():
    print(i)

#  most_common()

'''
Return a list of the n most common elements and their counts from the most common to the least. 
If n is omitted or None, most_common() returns all elements in the counter. 
Elements with equal counts are ordered in the order first encountered:
'''

c7 = Counter('abracadabara').most_common(3)
print(c7)

#  subtract()

'''
subtract(**kwargs)
subtract(iterable, /, **kwargs)
subtract(mapping, /, **kwargs)

Elements are subtracted from an iterable or from another mapping (or counter). 
Like dict.update() but subtracts counts instead of replacing them. 
Both inputs and outputs may be zero or negative.
'''

c8 = Counter(a=4, b=2, c=0, d=-2)
c9 = Counter(a=1, b=2, c=3, d=4, e=7)
c8.subtract(c9)
print(c8)
print(c9)

# total()

'''
Compute the sum of the counts.
'''

c10 = Counter(a=10, b=5, c=0, d=-2)
print(c10.total())

# ***** The usual dictionary methods are available for Counter objects except for two which work differently for counters. *****

# fromkeys(iterable) 
'''
This class method is not implemented for Counter objects.
'''

#  update()

'''
update(**kwargs)
update(iterable, /, **kwargs)
update(mapping, /, **kwargs)

Elements are counted from an iterable or added-in from another mapping (or counter). 
Like dict.update() but adds counts instead of replacing them. 
Also, the iterable is expected to be a sequence of elements, not a sequence of (key, value) pairs.
'''

# ++++++ with dict ++++++

d = {'apples': 2, 'bananas': 3}
d.update({'apples': 5, 'oranges': 1})

# Output: {'apples': 5, 'bananas': 3, 'oranges': 1}
# Note: 'apples' was overwritten from 2 to 5.
print(d) # o/p: 


#  ++++++ with Counter ++++++

c11 = Counter({'apples': 2, 'bananas': 3})
c11.update({'apples': 5, 'oranges': 1})

# Output: Counter({'apples': 7, 'bananas': 3, 'oranges': 1})
# Note: 'apples' count was added together (2 + 5 = 7).
print(c11)

# ++++++ counter with sequences ++++++
counts = Counter({'a': 2, 'b': 1})

# Updating with a list of elements
counts.update(['a', 'b', 'c', 'a'])
print(counts)
# Output: Counter({'a': 4, 'b': 2, 'c': 1})

# Updating with a string (counts character frequencies)
counts.update("banana")
# 'banana' adds: 3 'a's, 2 'n's, 1 'b'
print(counts)
# Output: Counter({'a': 7, 'b': 3, 'n': 2, 'c': 1})

# ++++++ dict with Iterables of Key-Value Pairs ++++++

d2 = {'a': 2, 'b': 1}

# Must pass (key, value) pairs
d2.update([('a', 10), ('c', 4)])
print(d2)
# Output: {'a': 10, 'b': 1, 'c': 4}

# Passing a flat list fails:
# d.update(['a', 'b']) -> ValueError: dictionary update sequence element #0 has length 1; 2 is required

# ++++++ Counter with keyword arguments ++++++

# Counter adds the keyword values
c12 = Counter({'x': 1})
c12.update(x=3, y=5)
print(c12)
# Output: Counter({'y': 5, 'x': 4})

# Dict overwrites the keyword values
d = {'x': 1}
d.update(x=3, y=5)
print(d)
# Output: {'x': 3, 'y': 5}


# *****************************************************

'''
Counters support rich comparison 
operators for equality, subset, and superset relationships: ==, !=, <, <=, >, >=. 
All of those tests treat missing elements as having zero counts so that Counter(a=1) == Counter(a=1, b=0) returns true.

Changed in version 3.10: Rich comparison operations were added.

Changed in version 3.10: In equality tests, missing elements are treated as having zero counts. Formerly, Counter(a=3) and Counter(a=3, b=0) were considered distinct.
'''

# Common patterns for working with Counter objects:

c = Counter(a=4, b=2, c=0, d=-2)

c.total()                       # total of all counts
c.clear()                       # reset all counts
list(c)                         # list unique elements
set(c)                          # convert to a set
dict(c)                         # convert to a regular dictionary
list_of_pairs = c.items()                       # access the (elem, cnt) pairs
Counter(dict(list_of_pairs))    # convert from a list of (elem, cnt) pairs
c.most_common()[:-n-1:-1]       # n least common elements
+c                              # remove zero and negative counts



c = Counter(a=3, b=1)
d = Counter(a=1, b=2)
c + d                       # add two counters together:  c[x] + d[x]

c - d                       # subtract (keeping only positive counts)

c & d                       # intersection:  min(c[x], d[x])

c | d                       # union:  max(c[x], d[x])

c == d                      # equality:  c[x] == d[x]

c <= d                      # inclusion:  c[x] <= d[x]


c = Counter(a=2, b=-4)
+c

-c

'''
Note Counters were primarily designed to work with positive integers to represent running counts; however, care was taken to not unnecessarily preclude use cases needing other types or negative values. To help with those use cases, this section documents the minimum range and type restrictions.
The Counter class itself is a dictionary subclass with no restrictions on its keys and values. The values are intended to be numbers representing counts, but you could store anything in the value field.

The most_common() method requires only that the values be orderable.

For in-place operations such as c[key] += 1, the value type need only support addition and subtraction. So fractions, floats, and decimals would work and negative values are supported. The same is also true for update() and subtract() which allow negative and zero values for both inputs and outputs.

The multiset methods are designed only for use cases with positive values. The inputs may be negative or zero, but only outputs with positive values are created. There are no type restrictions, but the value type needs to support addition, subtraction, and comparison.

The elements() method requires integer counts. It ignores zero and negative counts.
'''