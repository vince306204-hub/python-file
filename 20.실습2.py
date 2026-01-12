a=int(input("몇층찍을거니"))
for a in range(a,a+1):
    print(a*"*")
    for c in range(1,a+1):
        print(c*" "+(a-c)*"*")

a=int(input("몇층찍을거니"))
for a in range(a,a+1):
    print((a-a+1)*"*")
    for b in range(2,a+1):
        print(b*"*")

a=int(input("몇층찍을거니"))
for a in range(a,a+1):
    if a >= 1:
        print((a-2)*" ","*")
    for b in range(1,a):
        print((a-b-1)*" "+(b*2+1)*"*")