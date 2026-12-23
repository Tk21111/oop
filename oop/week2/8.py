def is_leap(year):
    #/4 -> !/100 -> /400
    result = False
    if year % 4 == 0:
        result = True
        if year % 100 == 0 and year % 400 != 0:
            result = False
            
    return result



def day_of_year(day, month, year):
    
    day_in_months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if is_leap(year):
        day_in_months[1] = 29
    
    day_passed = 0
    
    for i in range(month - 1):
        day_passed += day_in_months[i]
                
    day_passed+= day
    
    print(day_passed)
    return day_passed

    
assert is_leap(1988) == True
assert day_of_year(1,1,1988) == 1

