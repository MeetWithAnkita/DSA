chair = [1, 1, 1, 2, 0, 3]
H = 2 

def min_stack(chair, H):
    count = {}
    for i in chair:
        count[i] = count.get(i, 0 ) + 1 

    empty_place = 0 
    total_stack = 0 

    for i in count:
        if i != 0 :
            ch = count[i]
            stack = (ch + H - 1) // H
            total_stack += stack 
            empty_place += (stack * H - ch) 
    zero_ch = count.get(0, 0)
    remaining = max(0, zero_ch - empty_place )

    total_stack += (remaining + H - 1) // H
    return total_stack


print(min_stack(chair, H))

'''
Time complexity: O(N)
Space complexity: O(N) worst case.
'''