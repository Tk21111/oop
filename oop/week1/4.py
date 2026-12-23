try :
    number = input().strip()
    target = 6174
    steps = 0


    l_number = list(number.zfill(4))
    # print(l_number)
    if not number.isdigit() or len(number) > 4 or len(l_number) == l_number.count(l_number[0]):
        print("Invalid")
        exit()

    while True:
        number_parsed = number.zfill(4)
        lowwer = "".join(sorted(number_parsed, key=int))
        bigger = "".join(sorted(lowwer, reverse=True))
        
        result = int(bigger) - int(lowwer) 
        steps += 1
        print(f"{str(bigger).zfill(4)} - {str(lowwer).zfill(4)} = {str(result).zfill(4)}")

        if  result == target:
            break
        
        number = str(result)
        
    print(f"Steps: {steps}")
except (ValueError , TypeError):
    print("Invalid")