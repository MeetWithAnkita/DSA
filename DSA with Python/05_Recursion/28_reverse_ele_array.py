arr = [10, 20, 30, 40, 50]

# def reverse(arr, index):
#     if index == 0:
#         return arr[index]
#     return arr[index] , reverse(arr, index - 1)

# print(reverse(arr, len(arr) - 1))

def reverse(arr, left, right):
    if left >= right:
        return
    arr[left], arr[right] = arr[right], arr[left]
    reverse(arr, left+1, right - 1)
reverse(arr, 0, len(arr) - 1)

print(arr)