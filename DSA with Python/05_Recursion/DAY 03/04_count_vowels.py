'''
Problem: Given a string, count the total number of vowels 
using recursion.
'''
s = "education"
def count_vowels(s, index):
    if index < 0 :
        return 0
    if s[index] in "aeiouAEIOU":
        return 1 + count_vowels(s, index - 1)
    else:
        return count_vowels(s, index - 1)

print(count_vowels(s, len(s) - 1))