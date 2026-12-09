
# lo, hi = map(int, input().split())
try :
    lo, hi = map(int, input().split())
except ValueError:
    print("Invalid")
    exit()


# TODO: วน x และ y ทุกคู่ที่ lo <= x <= y <= hi
#       ถ้า x * y เป็น palindrome และมากกว่า best ให้จำค่าไว้พร้อม x, y
best = -1
a=0
b=0
for i in range(hi,lo -1,-1):
    for j in (range(i,lo -1,-1)):
        result = i * j
        
        if (str(result) == str(result)[::-1]):
            if result > best:
                a = j
                b = i
                best = result
            
# TODO: แสดงผล
if best == -1 :
    print("None")
else :
    print(best,"=",a,"x",b)