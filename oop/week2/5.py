def count_minus(text):
    text_list = text.split(" ")
    
    #filter out not numa
    try :
        minus_list = [num for num in text_list if int(num) < 0]
    except (ValueError , TypeError):
        return "Invalid"

    print(minus_list)
    return len(minus_list)


# assert count_minus("1 -2 3 -4") == 2
print("====")
# assert count_minus("-3 abc --3 -7") == 2
count_minus("abc -4.5 --3 - 3- -12a")