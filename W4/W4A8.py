n=int(input())
so_tinh=n
count=0
while True:
    test=0
    so_tinh=n
    while so_tinh>0:
        so_cuoi=so_tinh%10
        test=test*10+so_cuoi
        so_tinh=so_tinh//10
    if n==test:
        break
    n+=test
    count+=1
print(count,test)