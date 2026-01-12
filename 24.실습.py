import random
title = []
while True:
    a=int(input("1) 게임 시작  2) 랭킹 보기  3) 도움말 4) 관리자 모드 5) 게임 종료"))
    if a == 1: 
        시도횟수 = 1
        print("게임시작")
        c = int(input("난이도선택1,2,3"))
        if c == 1:
            print("난이도쉬움")
            a = random.randint(1,50)
            print(a)
            while True:
                b = int(input("숫자를 맞추시오"))
                시도횟수 += 1
                if a == b:
                    print(f"정답입니다 {a}였고, 시도횟수는 {시도횟수-1}번입니다 ")
                    e = input("이름을 입력하세요")
                    rank = 시도횟수-1
                    title.append([rank,e])
                    z = int(input("1.다시하기 2.게임종료"))    
                    if z == 1:
                        a = random.randint(1,50) 
                        시도횟수 = 1
                    elif z == 2:
                        print("게임종료")
                        break
                elif a !=b and 시도횟수 == 4:
                    print(f"10의자리는 {a//10}입니다")
                elif a < b and a%2==0:
                    print("다운이고 짝수입니다.")
                elif a < b and a%2!=0:
                    print("다운이고 홀수입니다.")
                elif a > b and a%2 ==0:
                    print("업이고 짝수입니다")
                elif a > b and a%2 !=0:
                    print("업이고 홀수입니다")
                
        elif c == 2:
            print("난이도보통")
            a = random.randint(1,100)
            while True:
                b = int(input("숫자를 맞추시오"))
                시도횟수 += 1
                if a == b:
                    print(f"정답입니다 {a}였고, 시도횟수는 {시도횟수-1}번입니다 ")
                    e = input("이름을 입력하세요")
                    rank = 시도횟수-1
                    title.append([rank,e])
                    z = int(input("1.다시하기 2.게임종료"))
                    while z != 1:
                        a = random.randint(1,100) 
                        시도횟수 = 1
                        break
                    if z == 2:
                        print("게임종료")
                        break
                elif a !=b and 시도횟수 == 4:
                    print(f"10의자리는 {a//10}입니다")
                elif a < b and a%2==0:
                    print("다운이고 짝수입니다.")
                elif a < b and a%2!=0:
                    print("다운이고 홀수입니다.")
                elif a > b and a%2 ==0:
                    print("업이고 짝수입니다")
                elif a > b and a%2 !=0:
                    print("업이고 홀수입니다") 
        elif c == 3:
            print("난이도어려움")
            a = random.randint(1,500)
            while True:
                b = int(input("숫자를 맞추시오"))
                시도횟수 += 1
                if a == b:
                    print(f"정답입니다 {a}였고, 시도횟수는 {시도횟수-1}번입니다 ")
                    e = input("이름을 입력하세요")
                    rank = 시도횟수-1
                    title.append([rank,e])
                    z = int(input("1.다시하기 2.게임종료"))
                    while z == 1:
                        a = random.randint(1,500) 
                        시도횟수 = 1
                        break
                    if z == 2:
                        print("게임종료")
                        break
                elif a !=b and 시도횟수 == 4:
                    print(f"100의자리는 {a//100}입니다")
                elif a < b and a%2==0:
                    print("다운이고 짝수입니다.")
                elif a < b and a%2!=0:
                    print("다운이고 홀수입니다.")
                elif a > b and a%2 ==0:
                    print("업이고 짝수입니다")
                elif a > b and a%2 !=0:
                    print("업이고 홀수입니다")                    
        else:
            print("게임종료")

    elif a == 2:
        print("랭킹보기")
        title.sort()
        print(title[0:5])
            
    elif a == 3:
        print("숫자 맞추기 게임입니다. 틀리면 홀수 짝수 및 업다운 힌트를 줍니다. 3회틀리면 추가 힌트도 있습니다. 1등에 도전하세요.")

    elif a == 4:
        print("관리자모드")
        r = int(input("1.랭킹초기화 2.랭킹 1등에게 무료 로또번호 추첨을 해드립니다."))
        if r == 1:
            title = []
        elif r == 2:
            print(f"{title[0][1]}님 번호를 추첨해드릴게요")
            import random
            li=[]
            while True:
                    print("추첨")
                    p = int(input("1.자동 2.반자동 3.종료"))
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
                    elif p == 3:
                        print("종료")
                        break            
    elif a == 5:
        print("게임종료")
        break