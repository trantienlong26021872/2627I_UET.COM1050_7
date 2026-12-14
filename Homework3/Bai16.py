n=int(input())
countchan=0
countle=0
while n>0:
    test=n%10
    if test%2==0:
        countchan+=1
    else:
        countle+=1
    n=(n-test)//10
print(countchan,countle)