n = 5 
def product_nos(n):
    if n == 0 :
        return 1 
    return n * product_nos(n - 1)

print(product_nos(n))
'''
Complexity
- Time: O(n)
- Auxiliary space: O(n)
'''