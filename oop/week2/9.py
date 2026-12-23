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
    
    #account for leap yes
    day_in_months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if is_leap(year):
        day_in_months[1] = 29
    
    day_passed = 0
    
    # +month
    for i in range(month - 1):
        day_passed += day_in_months[i]
    #+day                
    day_passed+= day
    
    return day_passed

def date_diff(date1, date2):
    
    day_passed = 0
    
    y1 = int(date1.split("-")[2])
    y2 = int(date2.split("-")[2])
    
    #same year
    if y1 == y2 :
        tmp = day_of_year(*map(int, date2.split("-")))
        tmp -= day_of_year(*map(int, date1.split("-")))
        return tmp + 1
    
    #diff year
    day_passed += (day_in_year(y1) - day_of_year(*map(int, date1.split("-"))) )   
    print(day_passed) 
    day_passed += day_of_year(*map(int, date2.split("-"))) 
    print(day_passed) 

    for y in range(y1 + 1 ,y2):
        day_passed += day_in_year(str(y))
    
    print(day_passed)
    return day_passed + 1
    

assert date_diff("5-5-2025", "5-5-2025") == 731
