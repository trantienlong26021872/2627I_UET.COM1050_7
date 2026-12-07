n=int(input())
danhsach=""
for i in range(1,n+1):
    a=i*i
    if a<=n:
        if len(set(str(a)))==len(str(a)):
            danhsach+=str(a) + " "
if len(danhsach)!=0:
    print(danhsach)
else:
    print("khong co so chinh phuong phu hop")