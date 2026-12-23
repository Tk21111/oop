pw = input()

# ข้อความของกฎแต่ละข้อ เรียงตามลำดับที่ต้องตรวจ
MESSAGES = [
    'too short',
    'missing uppercase',
    'missing lowercase',
    'missing digit',
    'missing special character',
    'contains space',
    'has 3 repeated characters',
]
CHECK = []
for b in MESSAGES:
    CHECK.append(0)

CHECK[0] = 1
CHECK[5] = 1
CHECK[6] = 1
    
# TODO: นับ upper, lower, digit, special
#too short < 8
if len(pw) < 8:
    CHECK[0] = 0
#contain space
pw_parse = "".join(pw.split())
if len(pw) > len(pw_parse):
    CHECK[5] = 0

char_check = ""
char_count = 0
for ch in pw:
    if ch != char_check:
        char_check = ch
        char_count = 1
    else:
        char_count += 1
        if char_count >= 3:
            CHECK[6] = 0   
     
    if ch.isupper() :
        CHECK[1] += 1
    if ch.islower() :
        CHECK[2] += 1
    if ch.isdigit() :
        CHECK[3] += 1
    if not ch.isalnum() and not ch.isspace():
        CHECK[4] += 1
        
# TODO: แสดงผลตามรูปแบบ
strenght = ""
check_sum = CHECK.count(0)
if check_sum >= 3:
    strenght = "Weak"
elif check_sum >= 1:
    strenght = "Medium"
else :
    strenght = "Strong"
    
print(f"Upper: {CHECK[1]}, Lower: {CHECK[2]}, Digit: {CHECK[3]}, Special: {CHECK[4]}")
print(f"Strength: {strenght}")
for i in range(len(CHECK)):
    if CHECK[i] == 0:
        print(f"- {MESSAGES[i]}")    
