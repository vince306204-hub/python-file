""" 너무 많은 것을 아는 건 고통입니다 최소한의 주석으로 최대한의 정보를 이해하세요  """

import random
import os
filename = "ranking.txt"

# 1) 파일 없으면 생성
if not os.path.exists(filename):
    f = open(filename, "w", encoding="utf-8")
    f.close()

# 2) 파일에서 랭킹 불러오기 -> [[tries, name], [tries, name], ...]
ranking = []

f = open(filename, "r", encoding="utf-8")
lines = f.readlines()
f.close()

for line in lines:
    line = line.strip()  # 줄 끝 개행 제거
    if line == "":
        continue

    parts = line.split(",")   # ["3", "철수"]
    if len(parts) != 2:
        continue

    tries_str = parts[0].strip()
    name = parts[1].strip()

    # tries가 숫자인지 간단히 확인
    if tries_str.isdigit():
        tries = int(tries_str)
        ranking.append([tries, name])

# 3) 기존 TOP5 출력
ranking.sort()  # tries(시도횟수) 기준 오름차순 정렬 (리스트 첫 값 기준)
print("\n===== 기존 랭킹 TOP 5 =====")
if len(ranking) == 0:
    print("아직 랭킹 기록이 없습니다.")
else:
    top = ranking[:5]
    for i in range(len(top)):
        print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")
print("==========================\n")

def ht(x, tries=1): #def 함수 game() 속 숫자 맞추기를 돌리기 위한 코드
    while True: #게임시작
        try:#숫자외에 다른걸 입력해도 돌아가기위해 적어둔 try
            b = int(input("숫자를 맞추시오"))
        except ValueError:#숫자가 아닌 문자를 입력하면 에러발생
            print("숫자를 입력하세요")
        else:#숫자를 입력하면 아래 코드 실행
            tries +=1#아래코드가 틀리면 하나씩 추가하며 카운팅가능
            if x == b:#정답일경우 아래 프린트가 나타남
                print(f"정답입니다 {x}였고, 시도횟수는 {tries-1}번입니다 ")
                # 5) 닉네임 입력 받고 랭킹에 추가
                name = input("닉네임을 입력하세요: ").strip()
                if name == "":
                    name = "익명"

                ranking.append([tries, name])
                try:#숫자 1,2외에 다른걸 입력해도 돌아가기위해 적어둔 try
                    z = int(input("1.다시하기 2.게임종료"))    
                except ValueError:
                    print("1 or 2눌러")
                else:    
                    if z == 1: #다시하기하면 x값을 다시 랜덤으로 돌리고 시도횟수 초기화가됨
                        x = random.randint(1,50) 
                        tries = 1
                    elif z == 2:
                        print("게임종료")
                        break
            elif x !=b and tries == 4:#아래 전부 x와 b가 일치하지 않을 때 힌트를 주기위한 코드
                print(f"10의자리는 {x//10}입니다")
            elif x < b and x%2==0:
                print("다운이고 짝수입니다.")
            elif x < b and x%2!=0:
                print("다운이고 홀수입니다.")
            elif x > b and x%2 ==0:
                print("업이고 짝수입니다")
            elif x > b and x%2 !=0:
                print("업이고 홀수입니다")

def game(): #난이도 선택후 업앤다운 게임을 실행하기 위한 코드 난이도
    
    print("게임시작")
    try:#숫자 1,2외에 다른걸 입력해도 돌아가기위해 적어둔 try
        c = int(input("난이도선택1,2,3"))
    except ValueError:
        print("숫자 123중에고르세요")
    else:
        if c == 1:#난이도쉬움 1-50사이의 랜덤업앤다운게임
            print("난이도쉬움")
            x = random.randint(1,50)
            print(x)
            ht(x)
        elif c == 2:#난이도보통의 1-100사이의 랜덤업앤다운게임
            print("난이도보통")
            x = random.randint(1,100)
            ht(x)
        elif c == 3:#난이도어려움의 1-500사이의 랜덤업앤다운게임
            print("난이도어려움")
            x = random.randint(1,500)
            ht(x)

def man(ranking): #관리자 모드를 실행하기 위해 정리한 코드
    print("관리자모드")
    try: #숫자 1,2외에 다른걸 입력해도 돌아가기위해 적어둔 try
        r = int(input("1.랭킹초기화 2.랭킹 1등에게 무료 로또번호 추첨을 해드립니다."))
    except ValueError:
        print("1,2입력해라") 
    else:
        if r == 1:
            ranking = []
        elif r == 2:
            print(f"{ranking[0][1]}님 번호를 추첨해드릴게요")#업앤다운등수 딕셔너리에 저장된값으로 순서지정해서 1등이름 불러오기
            import random
            li=[]
            while True:
                    print("추첨")
                    try: #숫자 외에 다른걸 입력해도 돌아가기위해 적어둔 try
                        p = int(input("1.자동 2.반자동 3.종료"))
                    except ValueError:
                        print("숫자입력해라")
                    else:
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
                            try:
                                o = int(input("수동기입할갯수"))
                            except ValueError:
                                print("숫자를써라")
                            else:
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
        return ranking

def main(ranking):
    while True: #전체 업앤다운 실행코드
        try:#숫자 1,2외에 다른걸 입력해도 돌아가기위해 적어둔 try tem으로 숫자 1-5만 입력가능하게 만듦
            a=int(input("1) 게임 시작  2) 랭킹 보기  3) 도움말 4) 관리자 모드 5) 게임 종료"))
            temp = [0,0,0,0,0]
            temp[a-1]#위에 temp가 총5개의 항목만 있기 때문에 a=6 부턴 오류를 발생에 인덱스에러를 만들게함
        except ValueError:
            print("숫자 1,2,3,4,5중에 입력해야 합니다.")
        except IndexError:
            print("숫자 1,2,3,4,5중에 입력해야 합니다.")
        else:    
            if a ==1:
                tries = 1   
                game()

            elif a == 2:
                print("랭킹보기")
                ranking.sort()
                print("\n===== 최신 랭킹 TOP 5 =====")
                top = ranking[:5]
                for i in range(len(top)):
                    print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")
                
            elif a == 3:
                print("숫자 맞추기 게임입니다. 틀리면 홀수 짝수 및 업다운 힌트를 줍니다. 3회틀리면 추가 힌트도 있습니다. 1등에 도전하세요.")

            elif a == 4:
                ranking = man(ranking)

            elif a == 5:
                print("게임종료")
                break
main(ranking)

# 7) 정렬 후 TOP5 출력
ranking.sort()

print("\n===== 최신 랭킹 TOP 5 =====")
top = ranking[:5]
for i in range(len(top)):
    print(f"{i+1}위) {top[i][1]} - {top[i][0]}회")
print("==========================")