arr = [12, 45, 7, 89, 23]

def sum_array_elements(arr, index):
    if index == len(arr) - 1:
        return arr[index]
    return (arr[index] + sum_array_elements(arr, index+ 1))
print(sum_array_elements(arr, 0))
'''
Complexity analysis
- Time Complexity: O(n)
- Auxiliary Space Complexity: O(n) 
due to the recursive call stack.
'''