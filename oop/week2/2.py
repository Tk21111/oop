def max_product_pair(lst):

    if len(lst) < 2:
        return "Invalid"
    
    a = lst[0]
    b = lst[1]
    
    
    for i in range(len(lst)-1):
        for j in range(i+1 , len(lst)):
            if lst[i] * lst[j] > a * b:
                a = lst[i]
                b = lst[j]
    
    if a > b:
        return (b,a)
    return (a,b)

assert max_product_pair([1, 3, 5, 2, 6]) == (5, 6) #เพราะ 5 × 6 = 30
assert max_product_pair([-10, -3, 1, 2]) == (-10, -3) #เพราะ (-10) × (-3) = 30
assert max_product_pair([-3, 1, 3, -1]) == (-3, -1)