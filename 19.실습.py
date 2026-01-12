#while문 사용
# 1누르면 "게임시작"
# 2누르면 "게임종료"

while True:
    a=int(input("숫자입력"))
    if a == 1: 
        print("게임시작")
    
    elif a ==2:
        print("게임종료")
        break
    else:
        print("1or2눌러라")