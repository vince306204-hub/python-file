""" li = [[1,2,3,4,5,6],[1,2,3,4,5,6],[1,2,3,4,5,6],[1,2,3,4,5,6]]
lotto = [1,2,3,4,5,6]
for i in range(len(li)): #0 1 2 3
    print(i+1, "회차", end = "")
    for j in range(6): #0 1 2 3 4 5
        print(li[i][j], end = " ")
    print() """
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
            lotto = []
            o = int(input("수동몇개할거요"))
            while len(lotto) < o:
                h = int(input("숫자를 입력하소"))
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
