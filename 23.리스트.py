""" #자료구조 - 리스트/튜플/딕셔너리/셋
nums = [1,2,3] #리스트: 순서가있고, 값변경가능
num = (1,2,3) #튜플: 순서있지만, 값변경 불가능
person = {"name1":"신형섭","name2":"가나다"} #딕셔너리 : 이름:값(키:값)
u = {1,2,3} #셋 : 중복을 허용하지 않는 구조입니다.

#리스트
nums = [1,2,3]
print(nums[1]) #012순이기 때문에 2를 원하면 보라색대괄호에 1입력
nums[2]=25 #재할당 값변경
print(nums)
nums2 = [2,52,35]
print(nums+nums2)
print(type(nums))
#구조변경 
for n in nums2:
    print(n*3)
for n in range(len(nums2)): #3 012
    print(n*4)  """
#리스트 슬라이싱
""" nums = [10,20,30,40,50]
print(nums[1:4]) #range start end
print(nums[:4])
print(nums[1:])
print(nums[::2]) #range랑 비슷한개념
print(nums[::-1]) """

scores = [60, 70, 74, 79, 15]
r_scores = scores[-3:]
print(r_scores) 
[60, 70, 74, 79, 15] #시간복잡도 공간복잡도 

#리스트 메서드 - 도구, 방법
#리스트.메서드()
nums = []
#nums = 00
nums.append("신형섭") #이름 추가
nums.append(13) #12 추가
nums.append([10,20]) #12 추가
print(nums) 
#2차원리스트 ['신형섭', 13, [10, 20]]
print(nums[2][1])
nums.insert(0,20)
print(nums)
nums.extend(["형섭"])
print(nums)

scores = [60, 70, 74, 79, 15]
for s in scores:
    if s >=  74:
        nums.append(s)
print(nums)

#삭제-[20, '신형섭', 13, [10, 20], '형섭', 74, 79]
nums.remove(20)
print(nums)
#삭제2 - pop() - 인덱스로 삭제 및 반환
last = nums.pop(2) #[10,20]을 지우겠다 저장 후 삭제
nums.pop(3)
print(last)
print(nums)
#삭제3-바로삭제
del nums[0]
print(nums)
#삭제4
""" nums.clear()
print(nums) """
#리스트 길이 확인 - len
print(len(nums))
#개수(탐색) - count
print(nums.count(13))
#위치 찾기(탐색) - index
print(nums.index(13))

#순서 정렬 - sort()
nums = [30, 10, 20] 
#nums.sort(reverse=False) #False 오름차순/True 내림차순, 기본은 오름차순
#뒤집기 - reverse
nums.reverse()
print(nums)