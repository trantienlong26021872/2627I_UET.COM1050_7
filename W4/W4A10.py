n=int(input())
lenmax=0
bestx=1
for i in range(1,n):
    count=1
    test=i
    while test!=1: 
        if test%2==0:
            test=test//2
            count+=1
        else:
            test=test*3+1
            count+=1
    if count>lenmax:
        lenmax=count
        bestx=i
print(bestx,lenmax)
