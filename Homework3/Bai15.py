n=int(input())
test=n
count=0
while test>0:
    n=test%10
    test=(test-n)//10
    count+=1
print(count)
