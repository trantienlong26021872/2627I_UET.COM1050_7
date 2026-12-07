n=int(input())
if n<=0 or n>=100:
    print("Error")
else:
    b=1
    for i in range(1,n+1):
        b=b*i
    print(b)