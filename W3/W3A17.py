a,b,c,d= map(int, input().split())
if a!=0 and b%a==0:
    q=b/a
    if q*b==c and q*c==d:
        print("day la csn")
    else:
        print("day khong phai la csn")
else:
    print("Error")