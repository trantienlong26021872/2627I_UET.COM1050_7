n= int(input())
thu=[]
if n< 2:
    print("Error")
else:
    for i in range(2,n):
        if n%i==0:
            for e in range(2,int(i**0.5)+1):
                if i%e==0:
                    break
            else:
                thu.append(i)
if len(thu)==0:
    print("khong co uoc nguyen to")
else:
    print(max(thu))