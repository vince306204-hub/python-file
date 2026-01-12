a=int(input("몇층찍을거니"))
for a in range(a,a+1):
    print(f"{a}층")
    for b in range(1,a+1):
        print(b*"*")
    for b in range(1,a+1):
        print((b-1)*" "+(a-b+1)*"*")
    for b in range(a):
        print((a-b-1)*" "+(b*2+1)*"*")
