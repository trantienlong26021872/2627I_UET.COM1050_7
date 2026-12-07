a,b,c=map(float, input().split())
if a+b>c and a+c>b and b+c>a and a>0 and b>0 and c>0:
    if a==b and b==c and c==a:
        print("Tam giac deu")
    elif a==b or b==c or c==a:
        print("Tam giac can")
    else:
        print("Tam giac thuong")
else:
    print("Khon phai la tam giac")