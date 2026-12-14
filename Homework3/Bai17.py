n=int(input())
tong=0
while n>0:
    test=n%10
    tong+=test
    n//=10
print(tong)