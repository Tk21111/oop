def count_minus(text):
    text_list = text.split(" ")
    
    #filter out not num
    text_list = [s for s in text_list if not s.isalpha()]
    print(text_list)
    minus_list = [num for num in text_list if isinstance(num,int) and int(num) < 0]
    print(minus_list)
    return minus_list


assert count_minus("1 -2 3 -4") == 2
assert count_minus("-3 abc -4.5 -7") == 2