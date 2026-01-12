""" #로또번호추출기
import random
lotto = []
a = random.randint(1,45)
#lotto.append()
#중복없이
#멤버쉽연산자 in , not in
a = 40
b = [12,40,45]
if a in b: #포함되어있다면
    print("있다")
else:
    print("없다.")

if a not in b: #포함되어있지않다면
    print("없다")
    append()
else:
    print("있다.")

[1,3,2,5,4,6] #6개가 출력됨
#결과값
#1회 : 1 2 3 4 5 6
#int값으로
 """
import random
li=[]
while True:
    a=int(input("1.추첨 2. 이력 3. 종료"))
    if a == 1:
        print("추첨")
        p = int(input("1.자동 2.반자동"))
        if p == 1:
            lotto = []
            while len(lotto) < 6:
                x = random.randint(1, 45)
                if x not in lotto:
                    lotto.append(x)
            lotto.sort()
            li.append(lotto)
            print(lotto)

        elif p == 2:
             lotto =[]
             o = int(input("수동기입할갯수"))
             while True:
                for i in range(o):
                    h = int(input(f"{i+1}번째 숫자입력"))
                    if 1 <= h <= 45 and h not in lotto:
                        lotto.append(h)
                        
                while len(lotto) < 6:
                    x = random.randint(1, 45)
                    if x not in lotto:
                        lotto.append(x)
                lotto.sort()
                li.append(lotto)
                print(lotto)

                if len(lotto) == 6:
                    break
            
    elif a ==2:
        for i in range(len(li)):
            print(f"{i+1}회차", end=" : ")
            for j in range(6):
                    print(li[i][j], end=" ")
            print()    
    elif a ==3:
         print("end")
         break



          