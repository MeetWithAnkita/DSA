'''
Given an integer, reverse its digits using recursion.
'''
n = 12345

# def reverse_digit(n):
#     if n == 0 :
#         return 0
#     print(n % 10, end= "" )
#     reverse_digit(n // 10)

# reverse_digit(n)

def reverse_digit(n, rev = 0):
    if n == 0 :
        return rev
    digit = n % 10 
    rev = rev * 10 + digit 

    return reverse_digit(n // 10, rev)

print(reverse_digit(n))