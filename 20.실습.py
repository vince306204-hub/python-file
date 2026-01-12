""" #중첩 for문
for dan in range(2,5):
    print(dan, "단")
    for num in range(1,10):
        print(f"{dan}x{num}={dan*num}") """

a=int(input("몇층찍을거니"))
for a in range(a,a+1):
    print(f"{a}층")
    for b in range(1,a+1):
        print(b*"*")
        
a=int(input("몇층찍을거니"))
for a in range(a,a+1):
    print(f"{a}층")
    for c in range(1,a+1):
        print(c*" "+(a-c+1)*"*")

a=int(input("몇층찍을거니"))
for a in range(a,a+1):
    print(f"{a}층")
    for b in range(a):
        print((a-b-1)*" "+(b*2+1)*"*")

