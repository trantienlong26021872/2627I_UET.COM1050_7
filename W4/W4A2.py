n=float(input())
while n!= int(n) or n<=0:
    n=float(input())
thu=True
if n<2:
    print("day khong phai la so nguyen to")
else:
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            thu=False
            break
    if thu:
        print("day la so nguyen to")
    else:
        print("day khong phai la so nguyen to")