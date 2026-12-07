'''
Given an integer, count how many even and odd digits it contains.
'''
n = 123456
def count_even_odd_digit(n):
    if n == 0:
        return (0, 0) 
    even_c, odd_c = count_even_odd_digit(n // 10)
    if (n % 10) % 2 == 0:
        return (even_c + 1, odd_c)
    else:
        return (even_c , odd_c +1)   


even, odd = count_even_odd_digit(123456)

print("Even digits:", even)
print("Odd digits:", odd)