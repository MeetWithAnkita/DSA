arr = [12, 45, 7, 89, 23]
def min_element_array(arr, index):
    if index == len(arr) - 1:
        return arr[index]
    return min(arr[index], min_element_array(arr, index + 1))

print(min_element_array(arr, 0))