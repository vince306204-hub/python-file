""" import random
c = ["가위", "바위", "보"]
a = random.choice(c)
print(a) """

#사용자가 입력하면 랜덤값과 비교 승/패
# 1.게임시작
#  1.3판2선승제
# 2. 단일게임
g = "가위"
b = "바위"
p = "보"

import random
c = [g, b, p]
a = random.choice(c)
while True:
    i = int(input("1번눌러 게임시작"))
    if i == 1:
        print("게임시작")
        h = int(input("1. 3판2선 2.단판"))
        if h ==1:
            print("3판2선제 시작")
            ddd = []
            aaa = []
            li  = []
            r = []
            while len(ddd) < 2 and len(aaa) <2:
                k=int(input("1.가위 2.바위 3.보"))
                if k == 1 and a == p:
                    print("승리")
                    li.append(k)
                    ddd.append(li)
                elif k == 2 and a == g:
                    print("승리")
                    li.append(k)
                    ddd.append(li)
                elif k == 3 and  a ==b:
                    print("승리")
                    li.append(k)
                    ddd.append(li)
                elif k == 1 and a == b:
                    print("패")
                    r.append(k)
                    aaa.append(r)
                elif k == 2 and a == p:
                    print("패")
                    r.append(k)
                    aaa.append(r)
                elif k == 3 and  a ==g:
                    print("패")
                    r.append(k)
                    aaa.append(r)
                else:
                    if len(ddd) == 2 and len(aaa) == 2:
                        break
                    

        c = [g, b, p]
        a = random.choice(c)
        if h == 2:
            print("단판시작")
            k=int(input("1.가위 2.바위 3.보"))
            if k == 1 and a == p:
                print("승리")
            elif k == 2 and a == g:
                print("승리")
            elif k == 3 and  a ==b:
                print("승리")
            elif k == 1 and a ==g:
                print("무")
            elif k == 2 and a == b:
                print("무")
            elif k == 3 and  a ==p:
                print("무")
            elif k == 1 and a ==b:
                print("패")
            elif k == 2 and a == p:
                print("패")
            elif k == 3 and  a ==g:
                print("패")