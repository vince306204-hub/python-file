#리스트 1차원 2차원
#딕셔너리
person = {"name1":"신형섭","age":29,"s":[1,2,3]} #이름:값 키:값
print(person)
print(type(person["age"]))
student = {"name":"신형섭", "age":29, "grade":4}
print("이름:", student['name'])

person["name1"] = "홍길동"
person["이름"] = "홍길동" #이름이란 항목이 없으면 오른쪽 끝에 새로저장
person["age"] = 21
print(person)

for k in person:
    print(k)        #key
    print(person[k])#value
#여러 학생 정보 관리
students = [
    {"name":"민수","score":80},
    {"name":"성민", "score":60},
    {"name":"은혁", "score":70}
    ]
for s in students:
    print(s["name"],s["score"])

total = 0
for s in students:
    total += s['score']
print("평균 점수:", total/len(students))

student = {"name":"신형섭", "age":29, "grade":4}
if student["grade"] >= 4:
    student["result"] = "우수학생"
else:
    student["result"] = "보통학생"
print(student)
#keys/ values/ items = use usually
#student = {"name":"신형섭", "age":29, "grade":4}
print(person.keys())
print(person.values())
print(person.items())
for k, v in person.items(): #(키,벨류)
    print(k,v)
#딕셔너리 메서드
#값 가져오기
print(person.get("age"))
print(person.get("name1"))
#값 추가/갱신
print(person.update({"age":23, "city":"seoul"}))
print(person)
#값 삭제1 - 완전삭제가아닌 휴지통
a = person.pop("s")
print(a)
print(person)
#값 삭제2 - 완전삭제
del person["이름"]
print(person)
#마지막 요소 삭제 - popitem()
k, v = person.popitem()
print(k,v)
print(person)
#전체삭제 clear()
#person.clear()
print(person)
print(len(person)) #정수로반환
#포함여부 (key 기준) in
print("name1" in person)
print("age" in person)
