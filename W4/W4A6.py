a,b=map(int, input().split())
if a==1:
    a+=1
c=0
for i in range(a,b+1):
    for a in range(2,int(i**0.5) +1):
        if i%a==0:
            break
    else:
        c+=i
print(c)