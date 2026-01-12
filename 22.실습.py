""" #내장/외장 라이브러리 
import random #내장 라이브러리 import는 하나만 콕찝어
a = random.randint(1,100) #1부터 100까지 정수값 반환
print(a)
#업앤다운 게임 """
while True:
    시도횟수= 1
    a=int(input("1번눌러시작그외버튼눌러종료"))
    if a == 1: 
        print("게임시작")
        import random
        a = random.randint(1,100)
        while True:
            b = int(input("숫자를 맞추시오"))
            시도횟수 += 1
            if a == b:
                print(f"정답입니다 {a}였고, 시도횟수는 {시도횟수-1}번입니다 ")
                break
            elif a < b:
                print("다운")
            elif a > b:
                print("업")
    else:
        print("게임종료")
        break