n=int(input())
if 1<=n<=1000:
    a=0
    for i in range(n+1):
       a+= i
    print("Tong:",a)
else:
    print("Error")