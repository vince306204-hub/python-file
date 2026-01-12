#셋 set
#생성/출력 (중복제거 + 순서 없음)
s = {10,20,20,30}
print(s)
#값추가 
s.add(40)
#여러값추가 - update()
s.update([10,20,30,50])

#값삭제1 -remove()
#s.remove(99) #error
s.remove(30)
#값삭제2 - discard()
s.discard(99) #없으면 없는대로 삭제
#값삭제3-pop() random값 삭제 후 반환
x = s.pop()
print(x)
print(s)
#전체삭제 - clear()
#s.clear()
print(20 in s) #제일연산이빠름
names = ["민수","철수","민수","영희"]
unique = set(names)
print(unique)
# a = list((10,20,30))

#집합연산 
a = {1,2,3}
b = {3,4,5}
print(a | b) #합집합    or 
print(a & b) #교집합    and
print(a - b) #차집합    not
print(a ^ b) #대칭차집합 xor

#비트연산자와 논리연산자
print("" or "문자")  #앞이 비어있으면 뒤를 선택
print("문" or "문자") #앞이 있으면 앞을 선택
print(0 and 999)     #앞이 False면 앞을 반환
print(10 and 999)   #앞이 True면 뒤를 반환

#좌석 배치 변경 전/후
before = {("A",1),("A",2),("B",1)}
after = {("A",1),("B",1),("B",2)}
print("공통좌석:", before & after)
print("사라진좌석:", before - after)
print("추가된좌석:", after - before)
print("변경된좌석:", before ^ after)
