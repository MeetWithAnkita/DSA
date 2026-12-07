'''
Count occurrences of a given digit
'''
n = 12233421
target = 2
count = 0

def count_target_digit(n, target):
    if n == 0 :
        return 0 
    if n % 10 == target:
        return 1 + count_target_digit(n // 10, target)
    else:
        return count_target_digit(n // 10, target)

print(count_target_digit(n, target))