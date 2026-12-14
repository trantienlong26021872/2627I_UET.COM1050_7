n=int(input())
fibn=0
a=0
b=1
while a+b<n:
    fibn=a+b
    a=b
    b=fibn
print(fibn)