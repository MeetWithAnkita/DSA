arr = [12, 45, 7, 89, 23]

def max_ele(arr, index):
    if index == len(arr) - 1 :
        return arr[index]   
    max_no = max_ele(arr, index + 1)
    return max(arr[index], max_no)

print(max_ele(arr, 0))