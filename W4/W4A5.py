n=int(input())
a=list(map(int, input().split()))
for i in a:
    if i-42==0:
        print("I've found the meaning of life!")
        break
else:
    print("It's a joke!")
