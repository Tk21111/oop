t_in, t_out = "-7:00 23:00".split()


# TODO: แยกชั่วโมงและนาทีของเวลาเข้า/ออก แล้วแปลงเป็นนาทีนับจาก 0:00
l_out= t_out.split(":")
l_in = t_in.split(":")

if not l_out[0].isdigit() or not l_out[0].isdigit() or not l_in[0].isdigit() or not l_out[0].isdigit():
    print("Invalid")
    
else :
    
    H_out , T_out  = map(int , t_out.split(":"))
    H_in , T_in  = map(int,t_in.split(":"))
    
    if (H_out > 23 or H_out < 7) or (H_in > 23 or H_in < 7) or (T_out > 59 or T_out < 0) or (T_in > 59 or T_in < 0):
        print("Invalid")
    else :
        time_in = H_in * 60 + T_in
        time_out = H_out * 60 + T_out

        # TODO: ตรวจสอบความถูกต้องของข้อมูล (ถ้าไม่ถูกต้องให้แสดง Invalid)
        if (time_in > time_out) or (time_in < 7*60 or time_in > 23*60) or (time_out < 7*60 or time_out > 23*60):
            print("Invalid")
            
        else :
            # TODO: คำนวณระยะเวลาและค่าบริการ แล้วแสดงผล
            H = H_out - H_in
            duration = divmod(time_out - time_in,60)
            print("Duration:",duration[0], "hr",duration[1],"min")
            
            total_min = time_out - time_in
            
            if total_min <= 15:
                print("Fee:" , 0 , "Baht")
            
            else :
                #after cal we add เศษ T -> H
                if duration[1] > 0 :
                    H += 1    
                if H <= 3 :
                    if H == 0:
                        print("Fee:" , 10, "Baht")
                    else :
                        print("Fee:" , 10*H , "Baht")
                elif H >= 4 and H <= 6:
                    #30 -> 3 * 10
                    #
                    print("Fee:" , 30 + ((H-3)*20), "Baht")
                else :
                    print("Fee:" , 200, "Baht")
