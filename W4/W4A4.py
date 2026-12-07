n=int(input())   
if n<0:
    n=-n
i=0
a=10
count=1
while i==0:
    if n%a==n:        
        break
    else:
        a*=10
        count+=1
print(count)
