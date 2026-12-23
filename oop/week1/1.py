try:
    a , b =  map(int , input().split(" "))
except ValueError:
    print("Invalid")
    print(f"Total: 0")
    exit()
list = []

if a > b :
    tmp = a 
    a = b
    b = tmp
for num in range(a,b+1):
    if num % 5 != 0 and (num % 7 == 0 or "7" in str(num)) :
        list.append(str(num))

if len(list) == 0:
    print("None")
else :    
    print(",".join(list))
    
print(f"Total: {len(list)}")