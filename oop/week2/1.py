def min_number(text):
    # TODO: return จำนวนเต็มที่น้อยที่สุดที่ไม่ขึ้นต้นด้วย 0
    result = ""
    
    if text is None:
        return "Invalid"
    
    l_number = text.split(" ")
    
    try :
        [int(n) for n in l_number]
    except ValueError:
        return "Invalid"
    l_number.sort()
    
    # print(l_number.count("0"))
    zero_count = l_number.count("0")
    if zero_count == len(l_number):
        result = "0"
    else :
        if zero_count > 0:
            result += l_number[zero_count]
        else:
            zero_count = -1
        
        for num in range(len(l_number)):
            if num == zero_count:
                continue
            
            result += l_number[num]
        
    return int(result)
    # pass
    

print(min_number("0 1 0"))