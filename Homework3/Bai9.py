n=int(input())
i=1
while i*i<=n:
    if i*i == n:
        print("Day la so chinh phuong")
        break 
    i+=1
else:
    print("Khong phai la so chinh phuong")
