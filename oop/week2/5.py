def is_neg(num):
    try:
        return int(num) < 0
    except ValueError:
        return False
    
def count_minus(text):
    
    if not isinstance(text,str):
        return "Invalid"
    
    text_list = text.split(" ")
    #filter out not numa
    minus_list = [num for num in text_list if is_neg(num)]


    print(minus_list)
    return len(minus_list)


# assert count_minus("1 -2 3 -4") == 2
print("====")
assert count_minus("-3 abc --3 -7") == 2
assert count_minus("abc -4.5 --3 - 3- -12a") == 0