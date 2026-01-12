#구구단
#for문 연산을 위해 작성
#input을 통해 몇 단 입력할까요?
#출력

""" a=int(input("몇단이니?"))
for i in range(1,10):
    print(str(a),"x",i,"=",a*i) """

a=int(input("몇단이니?"))
for i in range(1,10):
    print(f"{a} x {i}= {a*i}")