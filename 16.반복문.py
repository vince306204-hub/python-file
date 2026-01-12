#반복문
""" for 변수 in 반복횟수/범위:
    명령블록1
    명령블록2 """
""" #숫자열반복
for i in range(5): # 숫자를 쓰면 0부터 시작 01234
    print(i)
#문자반복
for i in range(5): 
    print("안녕하세요")

for i in range(5): 
    print(f"{i+1}위 입니다")

for i in range(1,6): #(stat, end) end는 본인이전까지
    print(f"{i}위 입니다")
 """
""" #300 400 500
for i in range(1):
    print(f"{i+3}00{i+4}00{i+5}00")

for i in range(3,6):
    print(i*100, end="")

for i in range(1,6,2): #(start, end, step)
    print(i) # 1+step
 """
""" #step 3의배수
for i in range(3,100,3):
    print(i)
#step없이 3배수 if사용
for i in range(1,34):
    x= i*3
    print(x)

for i in range(1,100):
    if i%3 == 0:
        print(i) """
""" *
**
***
****
*****
#for문은 무조건 1개만 / input("몇 층 찍으실건가요?")
*****
 ****
  ***
   **
    *

    * 
   ***
  *****
 *******
********* """
""" 
for i in range(1,6)
i= input("몇개찍을래")
if i =1:
    print(    *)
elif i =2:
    print(   ***)
elif i=3:
    print(  *****)
elif i=4:
    print( *******)
else:
    print(*********) """
print("*"*3)
f=int(input("몇층이니?"))
for i in range(1,f+1):
    print(i*"*")
for i in range(1,f+1):
    print(i*" "+(f-i+1)*"*")
f=int(input("몇층이니?"))
for i in range(f):
    print((f-i-1)*" "+(i*2+1)*"*")



