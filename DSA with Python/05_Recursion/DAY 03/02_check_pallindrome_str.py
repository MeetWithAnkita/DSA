'''
Problem: Given a string, check whether it is a palindrome 
using recursion.
'''
s = "madam"
def reverse(s, index, rev = ""):
    if index < 0:
        return rev
    rev = rev + s[index]
    return reverse(s, index - 1, rev)


def check_pallindrome(s):
    rev = reverse(s, len(s) - 1)
    return rev == s

print(check_pallindrome(s))