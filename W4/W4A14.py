n=int(input())
m=int(input())
while m!=0:
    test= n%m
    n=m
    m=test
    
print(n)