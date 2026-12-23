
try :
    target_char = input()

    if not target_char.isalpha():
        print("Invalid")
        exit()

    target_char = target_char.upper()
    if target_char == "A":
        print("A")
        exit()

    tmp_step = (ord(target_char) - 64 )*2 -1
    step = - tmp_step // 2

    # print(step +1 ,-step)
    step_lo = step + 1


    for i in range(step_lo,-step):
        ch = chr(abs(ord(target_char) - abs(i)))
        if(abs(i) == abs(step_lo)):
            print(f'{" "*abs(i)}{ch}')
        else :
            print(f'{" "*abs(i)}{ch}{" "*(abs(step_lo) - abs(i))}{" "*(abs(step_lo) - abs(i) -1)}{ch}')
        
except TypeError:
    print("Invalid")
#   a
#  b b
# c   c
#d     d

#0
#1
#3
#5