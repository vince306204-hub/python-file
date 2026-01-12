import random
li=[]
lotto = []

def lotbb(lotto):
    while len(lotto) < 6:
        x = random.randint(1, 45)
        if x not in lotto:
            lotto.append(x)
    lotto.sort()
    li.append(lotto)
    print(lotto)

def lotgame():
        print("추첨")
        p = int(input("1.자동 2.반자동"))
        if p == 1:
            lotto = []
            lotbb(lotto)
            return lotgame
        elif p == 2:
            lotto =[]
            o = int(input("수동기입할갯수"))
            while True:
                for i in range(o):
                    h = int(input(f"{i+1}번째 숫자입력"))
                    if 1 <= h <= 45 and h not in lotto:
                        lotto.append(h)
                        
                lotbb(lotto)

                if len(lotto) == 6:
                    break
        return lotgame

def lotmem():
        for i in range(len(li)):
            print(f"{i+1}회차", end=" : ")
            for j in range(6):
                    print(li[i][j], end=" ")
            print()    


while True:
    a=int(input("1.추첨 2. 이력 3. 종료"))
    if a == 1:
        lotgame()
            
    elif a ==2:
        lotmem()   

    elif a ==3:
         print("end")
         break