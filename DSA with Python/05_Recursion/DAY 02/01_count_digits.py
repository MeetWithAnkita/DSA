'''
Problem: Given an integer, count how many digits it contains using recursion.
'''

# n = 58329
n = 123456
def count_digit(n):
    if n == 0 :
        return 0 
    return 1 + count_digit(n // 10)
    

print(count_digit(n))