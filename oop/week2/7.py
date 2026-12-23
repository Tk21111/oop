def add_lists(x, y):
    # TODO: ใช้ list comprehension
    if not isinstance(x,list) or not isinstance(y,list):
        return "Invalid"
    if len(y) > len(x):
        tmp = x[:]
        x = y[:]
        y = tmp
    
    x = [int(i) for i in x]
    x = [int(y) for y in x]
    result = [x[index] + (y[index] if index < len(y) and y[index] is not None else 0) for index in range(len(x))]
    
    print(result)
    return result


assert add_lists([1, 2, 3], [4, 5, 6 , 7 ,8 ]) == [5, 7, 9 , 7 ,8]
assert add_lists([1, 2, 3], [10]) ==  [11, 2, 3]