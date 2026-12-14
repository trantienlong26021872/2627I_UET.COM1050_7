n=int(input())
count=0
while n>0:
    test=n%10
    for i in range(2,test):
        if test%i==0:
            break
        else:
            count+=1
    n//=10
print(count)
