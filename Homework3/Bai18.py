n=int(input())
k=1
while 3**k<=9:
    if n==3**k:
        print("n co dang 3k")
        break
    k+=1
else:
    print("n khong co dang yeu cau")
