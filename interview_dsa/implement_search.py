# Write a program to search for a given pattern within a string without using built-in string functions like find(), index(), or similar operators, regex.

#           Input Example 1:

#                 •   String: "The quick brown fox jumps over the lazy dog"

#                 •   Pattern to search: "brown fox"
                
                
                


# def find_pattern(pattern, text):
    
#     left, right = 0
#     temp = ""
    
#     while right < len(text):
#         temp += text[right]
#         if temp == pattern:
#             break
        
#         right += 1
            
# text = "The quick brown fox jumps over the lazy dog"
# pattern = "brown fox jumps over the "
# left = 0
# right = len(pattern) 

# if len(pattern) == 0 or len(pattern) > len(text):
#     print("not possible")
# else:
#     for i in range(len(text) - len(pattern) - 1):
#         if text[i:right] == pattern:
#             print(f"found: {text[i:right]}")
#             break
#         else:
#             right += 1


text = "The quick brown fox jumps over the lazy dog"
pattern = "brown fox jumps       over the "

def find_pattern(text, pattern):
    pat_len = len(pattern)
    right = pat_len
    if pat_len == 0 or pat_len > len(text):
        return "Not Possible to find the pattern"

    for i in range(len(text) - pat_len + 1):
        if text[i:right] == pattern:
            return f"Found: {text[i:right]}"

        right += 1

    return "Pattern not found"

print(find_pattern(text,pattern))
