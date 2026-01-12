#조건문
""" id = input("아이디써")
password = input("비번써")
a="1234"
if password == a:
    print("로그인 완료되었습니다.")
else:
    print("로그인이나 비밀번호가 틀렸습니다") """

#다중, 중첩 조건문
#로그인 하고,
#사용금액어느정도? input
#1000만 5000만 1억
""" id = input("아이디써")
password = input("비번써")
a="1234"
if password == a:
    print("로그인 완료되었습니다.")
    price = int(input("사용금액써"))

    if price > 100000000:
        print("블랙등급입니다")
    elif price > 50000000:
        print("골드등급입니다")
    elif price > 10000000:
        print("다이아등급입니다")
    else:
        print("일반회원입니다")

else:
    print("로그인이나 비밀번호가 틀렸습니다")
 """

# 여러분 카드에 얼마있나요?
t = "오늘 점심은"
x= int(input("얼마있냐"))
if x > 20000:
    print(f"{t}치킨이다")
elif x > 10000:
    print(f"{t}떡볶이다.")
else:
    print(f"{t}굶는다")