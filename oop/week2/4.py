def delete_minus(x):
   
   #check not list , sublist , int
    if(not isinstance(x,list) or not all([isinstance(sub_list,list) and all(isinstance(n,int) for n in sub_list ) for sub_list in x]) ):
        return "Invalid"
    #check not all int

    #check for >=0 and bring  up
    result = [
        [num for num in sub_list if int(num) >= 0]
        for sub_list in x 
    ]
    
    print(result)
    #filter out len(list) == 0 
    result = [ sub_list for sub_list in result if len(sub_list) != 0 ]
    return result

# assert delete_minus([0, -1]) == [0]
# assert delete_minus([[1, -3, 2], [-8, 5], [-1, -4, -3]]) == [[1, 2], [5]]

assert delete_minus([[0, -1], -2]) == [[0]]