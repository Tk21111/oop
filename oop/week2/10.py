day_in_months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def is_leap(year):
    #/4 -> !/100 -> /400
    result = False
    if year % 4 == 0:
        result = True
        if year % 100 == 0 and year % 400 != 0:
            result = False
    
    return result

def day_in_year(year):
    
    if(is_leap(int(year))):
        return 366
    return 365
        

def day_of_year(day, month, year):
    
    if is_leap(year):
        day_in_months[1] = 29
    else :
        day_in_months[1] = 28
    
    day_passed = 0
    
    for i in range(month - 1):
        day_passed += day_in_months[i]
                
    day_passed+= day
    
    return day_passed

def check_date_format(date):
    flag = False

    print(date)
    
    if not isinstance(date,str):
        flag = True
    for c in date:
        try :
            if (ord(str(c)) < 48 or ord(str(c)) > 57) and str(c) != "-":
                flag = True
                print(c)
                print("!alp")
                return flag
        except TypeError:
            flag = True
            return flag
    
    try :
        d , m , y = map(int,date.split("-"))
    except ValueError:
        flag = True
        return flag
    #change both cause day_in_months is global
    if is_leap(y):
        day_in_months[1] = 29
    else :
        day_in_months[1] = 28
        
    if len(date.split("-")) != 3:
        print("-")
        flag = True
    elif y < 1 :
        print("y < 1")
        flag = True
    elif m < 1 or m > 12:
        print(" m < 1 or m > 12")
        flag = True
    elif d < 1 or d > day_in_months[m -1]:
        print("d < 1 or d > day_in_months[m -1]")
        flag = True

    return flag
        
def check_diff_date(date1, date2):
    
    flag = False
    d1 , m1 , y1 = map(int,date1.split("-"))
    d2 , m2 , y2 = map(int,date2.split("-"))
    
    if y1 > y2 :
        flag = True
    elif y1 == y2 and m1 > m2 :
        flag = True
    elif m1 == m2 and d1 > d2:
        flag = True
    
    return flag


def date_diff(date1, date2):
    
    
    if check_date_format(date1) or check_date_format(date2):
        print("s")
        return -1 

    if check_diff_date(date1,date2):
        return -1
    day_passed = 0
    
    y1 = int(date1.split("-")[2])
    y2 = int(date2.split("-")[2])
    if y1 == y2 :
        tmp = day_of_year(*map(int, date2.split("-")))
        tmp -= day_of_year(*map(int, date1.split("-")))
        return tmp +1
    
    day_passed += (day_in_year(y1) - day_of_year(*map(int, date1.split("-"))) )   
    day_passed += day_of_year(*map(int, date2.split("-"))) 

    for y in range(y1 + 1 ,y2):
        day_passed += day_in_year(str(y))
    
    print(day_passed)
    return day_passed + 1
    

# assert date_diff("5-5-2025", "5-5-2025") == 731

assert date_diff("29-2-2023", "1-3-2023") == -1
print("===========")
assert date_diff("29-2-2024", "1-3-2024") == 2
print("===========")
assert check_diff_date("2-3-2024", "1-3-2024") == False