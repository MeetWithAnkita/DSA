'''
Find the sum of squares from 1 to N
'''
n = 4 
def sum_of_squares(n):
    if n == 0 :
        return 0
    return pow(n, 2) + sum_of_squares(n - 1)

print(sum_of_squares(n))

'''
Complexity
- Time: O(n)
- Auxiliary space: O(n)
'''